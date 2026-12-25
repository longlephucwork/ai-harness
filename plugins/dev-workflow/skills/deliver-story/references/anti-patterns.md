# Anti-patterns: don't design them, don't write them, don't pass them

Read the index, then only the groups whose trigger the story touches. A group that doesn't apply needs no line.

| Group | Read it when the change... |
|---|---|
| TX | opens or widens a DB transaction, writes to the DB and another system, handles a retried request or a message, or does read-modify-write, or writes data owned by more than one module |
| RC | adds or changes an outbound call, a retry, a consumer, a scheduled job, a pool or a queue |
| DQ | adds or changes a query, a list endpoint, a migration, a cache, or touches another service's tables, or adds a table or a copy of data |
| ST | adds a module, service, dependency, abstraction, flag, cross-module import, shared helper or new domain term |
| API | touches a route, controller, DTO, API contract, or a client that reads another API |
| SEC | adds an endpoint, reads data by a client-supplied id, touches an auth path, logging, secrets, or fetches a user-supplied URL, or adds a credential, role or internal caller |
| OPS | adds config, in-process state, logging, a new dependency or job, a risky release, infrastructure or a paid service |

Type: D = visible in the changed lines. C = changed lines plus one project fact. J = design judgement.

- Architect, design: in design.md write one line per triggered ID: `AP-id: avoided by <how>` or `n/a <why>`. J rows are yours.
- Coder: never write a D or C row, even when the design is silent. If the design requires one, log a QUESTION. In step 5b log `AP-id: clean | fixed` for each triggered ID.
- Review (plan and diff): a finding is `AP-id` + `file:line` that shows it + rating + fix. A line number is the line in the file on the story branch, never a line of the diff output; this holds for "clean" notes too. Re-open the cited lines before logging; drop any finding they don't show. Report only what this change adds or touches; older cases go to the backlog.
- Rating and reference: never rate a row yourself. `standards.md` lists every row (column "Signs") with a fixed severity and the published page: use those of the criterion the code fails. AP-ST-12 has none: Low.
- Exception: an ADR or a waiver (`<tasks_dir>/architecture-waivers.md`) the human approves. IDs are never renumbered.

## TX: transactions and consistency

| ID | Do not | In design | In diff | Fix | Type |
|---|---|---|---|---|---|
| AP-TX-1 | Do remote I/O inside a DB transaction (HTTP, broker publish, email, job enqueue, file I/O, sleep) | A remote call sits between begin and commit; nothing says what happens if commit fails after the call succeeded | HTTP/SDK client, `publish`/`send`/`enqueue`, mail or storage call inside a transactional method or block; transaction opened at controller or request level | Move the call out; write an outbox row in the transaction and send afterwards; make the side effect idempotent | C |
| AP-TX-2 | Write the same state change to two systems as two independent steps (dual write) | Two arrows from one service to two stores, no source of truth, no repair path | `save()` followed by `publish`/`index`/`cache.set` with no outbox, CDC or reconciliation; publish in a try/catch that only logs | Outbox row in the same local transaction plus a relay; idempotent consumers | J |
| AP-TX-3 | Accept a retriable write that is not idempotent | "Retry" or "at-least-once" with no dedup key and no key retention | Create/charge/send endpoint with no idempotency key and no unique constraint on a business key; key checked in a different transaction from the effect; key derived by hashing parameters | Caller-supplied key stored in the same transaction as the effect; replay the stored result; same key with different parameters is a validation error; bounded retention | C |
| AP-TX-4 | Write a message consumer that assumes one delivery | Handler with no dedup stated | Handler does `balance -= x`, `count += 1` or `INSERT` with no processed-message check | Processed-messages table keyed by (subscriber, message id), inserted in the handler's transaction, or dedup on the entity | C |
| AP-TX-5 | Hold a transaction open for long (user think time, whole request, loop over a large set) | Transaction spans requests or a wizard; batch job commits once at the end | Transaction opened in middleware or controller; loop over a large collection inside one transaction | Keep only the statements integrity needs; commit in batches; idle-in-transaction timeout | C |
| AP-TX-6 | Read-modify-write without a version check or lock (lost update) | Concurrently editable entity with no version or lock strategy named | find, change, save with no version column, no `WHERE version = ?`, no `SELECT ... FOR UPDATE`, no atomic `UPDATE`; check-then-insert with no unique constraint | Version check in the same transaction as the update; pessimistic lock when conflicts are likely | C |
| AP-TX-7 | Raise the isolation level without retrying serialization failures | Isolation raised, no retry stated; multi-row invariant enforced by application reads at the default level | REPEATABLE READ or SERIALIZABLE set with no retry on SQLSTATE 40001 | Retry the whole transaction on serialization failure | C |
| AP-TX-8 | Lock the same rows in different orders on different paths | (rarely visible) | Two code paths update the same tables or rows in opposite order; bulk update over an unsorted id list | One consistent lock order; retry deadlock victims | C |
| AP-TX-9 | Put one transaction across two services or two stores (2PC) | "Atomically update service A and service B" | XA/JTA or coordinator config; one transaction scope over two connections | Saga: local transactions with compensations, each step using an outbox | J |
| AP-TX-10 | Leave the consistency rule unstated | The change writes data of more than one owner, or reads a copy, and no line says which invariant is atomic and what may be stale for how long | One transaction writing rows owned by several modules; a child row changed without going through its parent | One transaction per aggregate; across aggregates, eventual, with the staleness the user sees written down | J |

## RC: remote calls, retries, overload

| ID | Do not | In design | In diff | Fix | Type |
|---|---|---|---|---|---|
| AP-RC-1 | Make a remote call with no explicit timeout | Remote call with no timeout stated | Client built without timeout arguments; library default relied on; pool `get()` with no timeout | Timeout on connect and on request, set from the dependency's high latency percentile | D |
| AP-RC-2 | Give a downstream call more time than its caller has | Timeouts don't shrink down the chain; attempts times per-try timeout plus backoff exceeds the caller's budget | Constant downstream timeout longer than the caller's; request context or cancel token not passed down; work continues after the client is gone | Pass the remaining deadline and cancellation downstream; fail fast | C |
| AP-RC-3 | Retry with no backoff or no jitter | Retry policy with no delay rule | Loop that retries immediately; sleep that is fixed or `base * 2^n` with no random term | Capped exponential backoff with randomization | D |
| AP-RC-4 | Retry without a limit | No max attempts or max time | `while(true)` around a call; `retry: forever` | At most 3 attempts by default, then surface the failure; cap total time | D |
| AP-RC-5 | Retry what cannot succeed or is not safe to repeat | No list of retryable errors | `catch (Exception)` then retry; predicate that ignores the status code; `Retry-After` ignored; retry wrapper around a create/payment/email call with no idempotency key | Retry only transient errors on idempotent operations; honour `Retry-After` | C |
| AP-RC-6 | Retry at several layers with no shared limit | Design names no single retry owner | Retry configured in SDK, HTTP client, gateway or mesh, and job scheduler for the same path | One layer owns retries; total volume bounded by a retry budget, token bucket or breaker | J |
| AP-RC-7 | Let one failing dependency take everything else down | No failure behaviour stated per dependency | One global client pool or executor for every dependency; containers with no resource limits | Separate pool or semaphore per dependency; a breaker or budget in front of it | J |
| AP-RC-8 | Use an unbounded queue or pool | Queue with no capacity stated | Unbounded in-memory queue or channel; unbounded executor; capacity set to max int | Bounded queue, small relative to workers; reject with 503 when full | D |
| AP-RC-9 | Add a fallback path that never runs in normal operation | Fallback to another system with no test and no load plan | `catch` then call a different system with no test; cache-miss fallback that hits the primary DB with no limit | Harden the main path, let the caller handle the error, or turn it into failover that runs all the time | J |
| AP-RC-10 | Synchronize timers across instances | (rarely visible) | Cron at minute 0 on every instance; all clients reconnecting at once | Jitter on timers, periodic jobs and delayed work | D |
| AP-RC-11 | Let a bad message loop forever | Consumer with no max delivery, no dead-letter queue, no owner | Handler catches everything and re-enqueues; no max-delivery or DLQ config; no alert on DLQ depth | Max delivery count; dead-letter with a reason; monitored DLQ with an owner | C |

## DQ: queries, schema, cache

| ID | Do not | In design | In diff | Fix | Type |
|---|---|---|---|---|---|
| AP-DQ-1 | Query inside a loop (N+1) | Per-item fetch described | ORM call or lazy association access inside `for`/`map`/`forEach`, a serializer, template or resolver; `await` in a loop over rows | One query: join, eager load or batch | D |
| AP-DQ-2 | Fetch more than the operation needs | List or export with no limit | `SELECT *` or full entity where few fields are used; `findAll()` then in-memory filter, sum or sort; list query with no `LIMIT` or no max page size | Select needed columns; filter and aggregate in the DB; paginate with a server-side maximum | D |
| AP-DQ-3 | Ship a breaking schema change in one step | Migration with no expand, migrate, contract plan and no rollback | Rename, drop, type change or NOT NULL without default shipped together with the code that needs it | Expand, migrate, contract in separate releases, each compatible with the previous code; versioned migration scripts | C |
| AP-DQ-4 | Misuse a cache: only copy, no expiry, wrong order | Cache with no source of truth, no TTL, no invalidation trigger | `cache.set` with no TTL; DB write with no invalidation; cache delete before the DB write; data written only to the cache; no path when the cache is down | The store is the truth; write the store, then invalidate; TTL set by acceptable staleness | C |
| AP-DQ-5 | Leave a hot, expensive key open to a stampede | Hot key with no miss-storm plan | Plain get, miss, compute, set on a hot key with no lock | Per-key lock, background recompute, or probabilistic early expiry | J |
| AP-DQ-6 | Read or write another service's tables | Service touches tables it doesn't own | Connection string, schema name or SQL for another service's tables; cross-schema join | One owning service per table; others use its API or events | C |
| AP-DQ-7 | Give one piece of data two writers, or keep a copy with no refresh rule | Data section names no owning module for a new table or column; a copy with no refresh trigger | A module writes a table that another module's repository owns | One owning module writes; others go through its public service; each copy names how it is refreshed | C |

## ST: structure

| ID | Do not | In design | In diff | Fix | Type |
|---|---|---|---|---|---|
| AP-ST-1 | Create a dependency cycle | Two modules or services that call each other | New import from A to B where B already imports A | Extract the shared part or invert the dependency | D |
| AP-ST-2 | Leak across layers | (rarely visible) | Controller with business branching or direct SQL; domain file importing an ORM, HTTP client, framework or cloud SDK | Controller parses, authorises, delegates, maps; domain defines the interfaces | D |
| AP-ST-3 | Grow a god class or god service | One unit owns unrelated responsibilities | New responsibility added to an already large `*Manager`/`*Util`/`*Service`; a module everything imports | Split by responsibility | C |
| AP-ST-4 | Build a distributed monolith | Shared library holding business entities; services that must be released together | One PR bumping the same shared library in several services | Share contracts and protocols only; shared business code stays inside one service | J |
| AP-ST-5 | Add a deployable unit with no named driver | New service, queue or datastore with no business driver and no simpler alternative recorded | (not visible) | Modular monolith first; the ADR names the driver and a rejected alternative | J |
| AP-ST-6 | Build for a need nobody has yet | Feature not traceable to an AC | Interface with one implementation and no test double; unused parameters, options or extension points | Delete it until it is needed | C |
| AP-ST-7 | Keep dead code or stale flags | Flag with no owner or removal date | Commented-out blocks; unused functions or exports; `legacy`/`old_` names; release flag never removed | Remove; every flag gets a removal task or expiry | C |
| AP-ST-8 | Copy-paste inside a module | (rarely visible) | Near-identical blocks in one diff; a fix applied to one of several copies | Extract inside the module, never across services (see AP-ST-4) | D |
| AP-ST-9 | Split modules by processing step, or let a storage format, wire format or vendor type show in a public interface | New module with no line saying which decision it hides; one likely change (format, vendor, storage) touches several modules | Public signature exposes a DB row, framework or SDK type; an upstream DTO or enum used inside business logic | One module per decision likely to change, behind a small interface; translate external models at the edge | J |
| AP-ST-10 | Use one name for two meanings, or a second name for an existing concept | Names differ from the glossary in `requirements.md`; a term such as Customer or Order means something else on the other side of a boundary the change crosses | Code names differ from the story's terms | Use the glossary term; where meanings differ, keep two models and translate at the boundary | J |
| AP-ST-11 | Stretch a shared helper to fit a caller that only looks alike | Plan step "generalise X" with no second caller that changes for the same reason | Shared function gains a boolean or mode parameter and a branch for one caller | Keep the duplicate; extract when the callers change for the same reason | C |
| AP-ST-12 | Build a new feature that can't be taken out | New capability with no `P-n` row and no `None: <why>` under "Parts"; wiring spread over many files | Code outside the part imports its inner files; feature logic added to existing modules beyond the listed wiring; no `removal check: PASS` in `coder-log.md` | One folder, one entry, listed wiring, one switch (`references/replaceable-parts.md`) | C |

## API: contracts

| ID | Do not | In design | In diff | Fix | Type |
|---|---|---|---|---|---|
| AP-API-1 | Expose or bind a DB entity directly | API mirrors the tables | Controller returns an ORM entity; request body bound onto an entity; response carries `password_hash`, `is_admin` or internal keys; no DTO | Request and response DTOs with an allow-list of fields | D |
| AP-API-2 | Return an unbounded collection | List endpoint with no paging | No default page size; `limit` with no maximum; client sort or field names passed through unchecked | Default and maximum limit | D |
| AP-API-3 | Break a contract without a version | Contract change with no version or deprecation note | Field removed or renamed, type changed, optional made required, status or URL changed, no new version | Additive change only, or a new version plus deprecation | C |
| AP-API-4 | Read a response you consume strictly | (rarely visible) | Deserializer that fails on unknown properties of a consumed response; enum switch on a remote value with no default | Read what you need, ignore the rest | C |
| AP-API-5 | Invent error shapes or leak internals | No shared error format | HTTP 200 with an error body; different error shapes; stack trace, SQL or raw exception text returned; 500 for a validation failure | One error format (RFC 9457 problem details) whose status matches the HTTP status | D |
| AP-API-6 | Give PUT, DELETE or GET a side effect on repeat | (rarely visible) | PUT that increments, appends or creates a new id; GET that writes | Make it safe to repeat; creation goes through POST with an idempotency key (AP-TX-3) | C |

## SEC: security by design

| ID | Do not | In design | In diff | Fix | Type |
|---|---|---|---|---|---|
| AP-SEC-1 | Reach an object by client-supplied id with no per-object check | No authorization rule per endpoint | Route with `:id` whose handler does `findById(id)` with no owner or tenant predicate or policy call; no negative test | Policy check on every access by client id; a test that user B cannot read user A's object | C |
| AP-SEC-2 | Leave a function open to the wrong role | Admin function with no role stated | Admin or internal route with no guard; protection only by hiding a button | Deny by default; guard on every route | C |
| AP-SEC-3 | Trust data from the client or a third party | No trust boundaries | String concatenation into SQL, shell, HTML or a path; price, role, user id or tenant id taken from the request body; server-side fetch of a user-supplied URL with no allow-list; third-party response used unvalidated | Validate on the server; identity from the session; allow-list outbound URLs | C |
| AP-SEC-4 | Put a secret in code or committed config | (rarely visible) | Literal key, token, password or connection string in source, a fixture, Dockerfile, CI file or committed `.env` | Environment or secret store | D |
| AP-SEC-5 | Log sensitive data | (rarely visible) | `log(request.body)`, `log(headers)`, a whole user or config object, `Authorization`/`Cookie`/`password`/`token`, full URLs with query strings | Omit, mask or hash | D |
| AP-SEC-6 | Open an endpoint with no rate limit or size cap | Public, auth or costly endpoint with no quota stated | New login, reset, OTP, signup, search, export, upload or paid-API endpoint with no limiter and no body-size cap | Rate limits, quotas, size caps | J |
| AP-SEC-7 | Fail open or swallow an error | (rarely visible) | `catch` in an auth or validation path that returns true or continues; empty `catch`; log-and-continue; default branch that grants access; resource with no cleanup | Every catch rethrows, returns an explicit failure, or denies; global handler as backstop | C |
| AP-SEC-8 | Give a credential, role or token more access than the story needs | New service account, DB role, API key or token with no permission list | Wildcard or admin role; one credential shared by unrelated components | List the permissions and grant only those | J |
| AP-SEC-9 | Trust a caller because of where it runs | Internal service call, job, queue consumer or admin tool with no authentication or authorization stated | Internal route or consumer with no auth check; "internal only" as the only control | Authenticate and authorise every entry point on the server | J |

## OPS: operability

| ID | Do not | In design | In diff | Fix | Type |
|---|---|---|---|---|---|
| AP-OPS-1 | Hard-code config | (rarely visible) | Literal URL, host, port or bucket in source; `if (env === 'production')`; new setting missing from the env example | One environment variable per setting | D |
| AP-OPS-2 | Keep state in the app process | Session, counter, lock or schedule held in memory or on local disk | Module-level mutable map used as cache, session, counter, queue or lock; upload on local disk read by a later request; in-process cron that duplicates at N instances | Move it to a backing service | C |
| AP-OPS-3 | Write logs nobody can follow | (rarely visible) | `print`/`console.log` instead of the project logger; file appender inside the app; outbound call or consumer that drops the request id | Event stream to stdout; one id linking all events of an interaction | D |
| AP-OPS-4 | Add a dependency or job with no signals | New DB, queue, cache, third-party API or job with no latency, error or saturation metric, no alert, no owner | External client with no instrumentation; alert with no action | Latency, traffic, errors, saturation; alerts only on actionable symptoms | J |
| AP-OPS-5 | Ship a risky change with no off switch | No "how to turn it off or roll back" section | Flag whose error path defaults to on | Ops or release toggle with a removal date, or a reversible migration (AP-DQ-3) | J |
| AP-OPS-6 | Create a client per request or block in an async handler | (rarely visible) | New HTTP client or DB connection per request or inside a loop; `.Result`, `.get()` or a sync I/O call in an async handler | Share clients; non-blocking I/O | D |
| AP-OPS-7 | Add infrastructure or a paid service with no load and cost line | New runtime, datastore, managed service or paid API with no expected load, peak, the limit this design reaches and main cost driver | (not visible) | One line each in Options; a cost choice is the human's (`DEC-n`) | J |

## Not a finding when

- AP-TX-1: the remote call is a read made before the transaction starts. A write "after commit" with no outbox is still AP-TX-2.
- AP-RC-4 vs AP-TX-3: retrying until success is only acceptable with an idempotency key, and still needs a limit and backoff.
- AP-RC-7: no breaker is needed for local in-memory resources, or for message consumers that already rely on built-in retries plus a dead-letter queue. A retry budget or token bucket counts as the bounding mechanism.
- AP-DQ-1 vs AP-DQ-2: fixing N+1 must not turn into fetching everything. One bounded query that selects what it uses.
- AP-ST-8 vs AP-ST-4: deduplicate inside a module or service, never by sharing business code across services.
- AP-ST-2 vs AP-ST-6: add an interface when a second implementation or a test double exists now, not for a future one.
- AP-OPS-5 vs AP-ST-7: a new flag is fine only with an owner and a removal date.
- AP-API-4 vs AP-SEC-3: be strict on input you accept as a server, tolerant on responses you read as a client.
- Simple CRUD with logic in services is not an anti-pattern; "anemic domain model" applies only when the project has chosen a domain model.
- AP-TX-10: one relational database and one owning module. "Strong, single transaction" is a complete answer.
- AP-ST-9 vs AP-ST-6: name the decision a module hides, but add an interface or adapter only when a second implementation or a test double exists now.
- AP-ST-11 vs AP-ST-8: the same business rule copied inside one module is still AP-ST-8. AP-ST-11 is look-alike code that changes for different reasons.
- AP-ST-12: applies only when `scope.md` says replaceable parts are on. Not then either for a bug fix, refactor, small change inside existing code, or something the whole app depends on. The design says `None: <why>`.
- AP-ST-12 vs AP-ST-6: the entry is a plain function or module. An interface, registry or plugin system added only to make a part swappable is AP-ST-6.
- AP-SEC-7: where denying is the unsafe outcome (a safety or availability-critical path), the design says so and an ADR records it.
- AP-OPS-7: the story adds no infrastructure and no paid service.
