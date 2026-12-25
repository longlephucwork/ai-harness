# Architecture criteria: the fixed part of every review

95 criteria, each with one fixed severity and the exact published page it comes from. Used by `check-architecture` (all areas) and by the architect in deliver-story (the areas the story touches). Text is our own short wording; the linked page is the authority.

References checked: 2026-12-25 · Expires: 2027-03-25

## Rules

- **Severity is fixed.** Copy it from the table. Never raise or lower it for a project, however small the gap looks. Changing one is an edit to this file, in a pull request.
- **How severity was set** (our rating, not the standard's). High: a gap can expose, corrupt or lose data, let someone act without permission, break existing clients, or take the service down. Medium: it degrades under load or failure, or makes an attack or incident harder to stop or see. Low: it costs maintainability or clarity only.
- **One status per criterion.** `gap`: at least one place fails; list every place in that one row, never one finding per place. `pass`: every place you looked at meets it. `n/a`: the application has nothing it applies to; say why. `unknown`: you could not check it; say why. There is no "partial". To decide the same way every time:
  - Nothing it applies to exists: `n/a`, never `pass`.
  - Something it asks for (a limit, a document, a setting) is missing: `gap`. `unknown` is only for what you can't open, such as a missing file or no access to production; name it. A visible failing place makes the row a `gap` even then.
  - One defect may fail several rows; mark each.
- **Walk every row in order**, also after a serious gap. "Signs" names the rows of `anti-patterns.md` that show what a failure looks like. Every row there has a criterion here, except AP-ST-12 (our own optional rule, Low).
- **Cite the row's own link.** Don't cite a standard from memory or add a section number that is not here.
- **Waivers.** `waived` = the gap is there, but the human approved the risk in the project's `<tasks_dir>/architecture-waivers.md` (template `architecture-waivers.md`) and the waiver has not expired. It covers only the places it names: another failing place makes the row a `gap`. The severity stays. Only the human approves a waiver, in their own words; never write one for them, suggest one only with the risk stated, and never treat an old ADR or a comment in code as one.
- **Expiry.** After the expiry date the criteria still apply, but the report says the references are out of date and a refresh is due. To refresh: open every linked page, check that it still says this and whether a newer edition exists, fix the rows, then set both dates (checked = today, expires = three months later), in a pull request to this plugin. Never move the date without opening the pages.
- IDs are never renumbered.

## SEC Security

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-SEC-1 | Every access to a record by a client-supplied id checks that this caller may use that record | High | AP-SEC-1 | [ASVS 5.0.0 V8.2.2 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md#v82-general-authorization-design); [OWASP API1:2023](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) |
| STD-SEC-2 | Every route and function allows only the roles with explicit permission | High | AP-SEC-2 | [ASVS 5.0.0 V8.2.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md#v82-general-authorization-design); [OWASP API5:2023](https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/) |
| STD-SEC-3 | Authorization is enforced on the server, never only in the client | High | AP-SEC-2 | [ASVS 5.0.0 V8.3.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md#v83-operation-level-authorization) |
| STD-SEC-4 | Database queries are parameterized or built by an ORM; no input is joined into query text | High | AP-SEC-3 | [ASVS 5.0.0 V1.2.4 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md#v12-injection-prevention) |
| STD-SEC-5 | Input is validated on the server against allowed values, patterns, ranges or an expected structure | High | AP-SEC-3 | [ASVS 5.0.0 V2.2.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md#v22-input-validation); [ASVS 5.0.0 V2.2.2 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md#v22-input-validation) |
| STD-SEC-6 | Every string has a maximum length, every array a maximum number of items, every upload a maximum size | Medium | AP-SEC-6 | [OWASP API4:2023](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/); [ASVS 5.0.0 V5.2.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x14-V5-File-Handling.md#v52-file-upload-and-content) |
| STD-SEC-7 | Login, reset, code and other costly endpoints limit how often a client can call them | High | AP-SEC-6 | [OWASP API4:2023](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/); [ASVS 5.0.0 V6.3.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x15-V6-Authentication.md#v63-general-authentication-security); [ASVS 5.0.0 V2.4.1 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md#v24-anti-automation) |
| STD-SEC-8 | Requests can only set the fields meant for that action (no mass assignment) | High | AP-API-1 | [ASVS 5.0.0 V15.3.3 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md#v153-defensive-coding); [OWASP API3:2023](https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/) |
| STD-SEC-9 | Responses return only the fields the caller needs and may see | High | AP-API-1 | [ASVS 5.0.0 V15.3.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md#v153-defensive-coding); [OWASP API3:2023](https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/) |
| STD-SEC-10 | Server-side calls to a user-supplied address go through an allowlist | High | AP-SEC-3 | [ASVS 5.0.0 V1.3.6 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x10-V1-Encoding-and-Sanitization.md#v13-sanitization); [OWASP API7:2023](https://owasp.org/API-Security/editions/2023/en/0xa7-server-side-request-forgery/) |
| STD-SEC-11 | Uploaded files are checked by type and content, and stored under a path the server chooses | High | AP-SEC-3 | [ASVS 5.0.0 V5.2.2 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x14-V5-File-Handling.md#v52-file-upload-and-content); [ASVS 5.0.0 V5.3.2 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x14-V5-File-Handling.md#v53-file-storage) |
| STD-SEC-12 | Passwords are stored with an approved, slow password hashing function | High | read the code | [ASVS 5.0.0 V11.4.2 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x20-V11-Cryptography.md#v114-hashing-and-hash-based-functions) |
| STD-SEC-13 | Tokens are verified by signature with an allowlist of algorithms before their content is used | High | read the code | [ASVS 5.0.0 V9.1.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x18-V9-Self-contained-Tokens.md#v91-token-source-and-integrity); [ASVS 5.0.0 V9.1.2 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x18-V9-Self-contained-Tokens.md#v91-token-source-and-integrity) |
| STD-SEC-14 | Logout, expiry and disabling an account stop the session from being used again | High | read the code | [ASVS 5.0.0 V7.4.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md#v74-session-termination); [ASVS 5.0.0 V7.4.2 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md#v74-session-termination) |
| STD-SEC-15 | Secrets are kept in a secret store or the environment, never in source code or build artifacts | High | AP-SEC-4 | [ASVS 5.0.0 V13.3.1 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x22-V13-Configuration.md#v133-secret-management); [Twelve-Factor III Config](https://12factor.net/config) |
| STD-SEC-16 | Service accounts and database roles have only the access they need | Medium | AP-SEC-8 | [ASVS 5.0.0 V13.2.2 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x22-V13-Configuration.md#v132-backend-communication-configuration) |
| STD-SEC-17 | Calls between backend components are authenticated | High | AP-SEC-9 | [ASVS 5.0.0 V13.2.1 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x22-V13-Configuration.md#v132-backend-communication-configuration) |
| STD-SEC-18 | External traffic uses TLS with no fallback to plain text | High | read the config | [ASVS 5.0.0 V12.2.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x21-V12-Secure-Communication.md#v122-https-communication-with-external-facing-services) |
| STD-SEC-19 | Credentials and personal data are not logged, or are masked, and are not put in URLs | High | AP-SEC-5 | [ASVS 5.0.0 V16.2.5 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v162-general-logging); [ASVS 5.0.0 V14.2.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x23-V14-Data-Protection.md#v142-general-data-protection) |
| STD-SEC-20 | An error in a check denies access or stops the operation (never fails open) | High | AP-SEC-7 | [ASVS 5.0.0 V16.5.3 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v165-error-handling); [OWASP Top 10 A10:2025](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/) |
| STD-SEC-21 | Failed logins, refused access and other security events are logged | Medium | read the code | [ASVS 5.0.0 V16.3.1 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v163-security-events); [ASVS 5.0.0 V16.3.2 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v163-security-events); [OWASP Top 10 A09:2025](https://owasp.org/Top10/2025/A09_2025-Security_Logging_and_Alerting_Failures/) |
| STD-SEC-22 | Debug modes are off in production | Medium | read the config | [ASVS 5.0.0 V13.4.2 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x22-V13-Configuration.md#v134-unintended-information-leakage) |
| STD-SEC-23 | Critical flows (login, access control, money, key business logic) have a threat model | Low | read the docs | [OWASP Top 10 A06:2025](https://owasp.org/Top10/2025/A06_2025-Insecure_Design/) |

## REL Reliability and resilience

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-REL-1 | Every remote call has an explicit timeout | High | AP-RC-1 | [AWS Well-Architected REL05-BP05](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp05.html); [Microsoft: partial failure strategies](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/implement-resilient-applications/partial-failure-strategies) |
| STD-REL-2 | Retries are limited in number and wait longer each time, with jitter | Medium | AP-RC-3, AP-RC-4 | [AWS Well-Architected REL05-BP03](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp03.html); [Microsoft: retries with backoff and jitter](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/implement-resilient-applications/implement-http-call-retries-exponential-backoff-polly); [Microsoft: resiliency patterns](https://learn.microsoft.com/en-us/dotnet/architecture/cloud-native/application-resiliency-patterns) |
| STD-REL-3 | Only calls that are safe to repeat are retried automatically | High | AP-RC-5, AP-TX-3 | [Google AIP-194](https://google.aip.dev/194); [AWS Well-Architected REL05-BP03](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp03.html) |
| STD-REL-4 | A write that clients may send twice has the effect once (request id or unique key) | High | AP-TX-3 | [AWS Well-Architected REL04-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel04-bp04.html); [Google AIP-155](https://google.aip.dev/155); [Zalando REST #229](https://opensource.zalando.com/restful-api-guidelines/#229) |
| STD-REL-5 | Event and message consumers tolerate duplicates | High | AP-TX-4 | [Zalando REST #214](https://opensource.zalando.com/restful-api-guidelines/#214) |
| STD-REL-6 | A business operation completes fully or is rolled back fully | High | AP-TX-10, AP-SEC-7 | [ASVS 5.0.0 V2.3.3 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md#v23-business-logic-security); [OWASP Top 10 A10:2025](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/) |
| STD-REL-7 | A database change and the event that announces it are stored atomically (for example an outbox) | High | AP-TX-2 | [Microsoft: atomicity when publishing events](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/multi-container-microservice-net-applications/subscribe-events#designing-atomicity-and-resiliency-when-publishing-to-the-event-bus) |
| STD-REL-8 | Limited stock, slots or balances cannot be booked twice by parallel requests, and no update silently overwrites another | High | AP-TX-6 | [ASVS 5.0.0 V2.3.4 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md#v23-business-logic-security); [PostgreSQL: explicit locking checks](https://www.postgresql.org/docs/current/applevel-consistency.html#NON-SERIALIZABLE-CONSISTENCY) |
| STD-REL-9 | The application keeps working safely when an external resource fails (circuit breaker, fallback or graceful degradation) | Medium | AP-RC-7 | [AWS Well-Architected REL05-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp01.html); [ASVS 5.0.0 V16.5.2 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v165-error-handling); [Microsoft: circuit breaker](https://learn.microsoft.com/en-us/dotnet/architecture/cloud-native/application-resiliency-patterns#circuit-breaker-pattern) |
| STD-REL-10 | One last-resort handler catches unhandled errors, logs them and keeps the process alive | Medium | AP-SEC-7 | [ASVS 5.0.0 V16.5.4 (L3)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v165-error-handling); [OWASP Top 10 A10:2025](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/) |
| STD-REL-11 | Only one layer retries a failing call | Medium | AP-RC-6 | [Google SRE Book: retries](https://sre.google/sre-book/addressing-cascading-failures/#retires); [AWS Well-Architected REL05-BP03](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp03.html) |
| STD-REL-12 | A call never gets more time than its caller has left (deadlines are passed on) | Medium | AP-RC-2 | [Google SRE Book: deadline propagation](https://sre.google/sre-book/addressing-cascading-failures/#deadline-propagation-1) |
| STD-REL-13 | Every queue (in memory, jobs or messages) has a size limit, and work beyond it is refused quickly; for pools and parallel calls see STD-PERF-3 | Medium | AP-RC-8 | [AWS Well-Architected REL05-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp04.html); [Google SRE Book: queue management](https://sre.google/sre-book/addressing-cascading-failures/#xref_cascading-failure_queue-management) |
| STD-REL-14 | Fallback paths are used or tested regularly, so a failure does not start untried behaviour | Medium | AP-RC-9 | [AWS Well-Architected REL11-BP05](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel11-bp05.html) |
| STD-REL-15 | Scheduled jobs do not all start at the same moment | Low | AP-RC-10 | [Google SRE Book: running large cron](https://sre.google/sre-book/distributed-periodic-scheduling/#running-large-cron) |
| STD-REL-16 | A message that keeps failing goes to a dead-letter queue after a set number of attempts | Medium | AP-RC-11 | [AWS SQS dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) |
| STD-REL-17 | Data is backed up, and restoring it is tested | High | read the docs and config | [AWS Well-Architected REL09-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp01.html); [AWS Well-Architected REL09-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html) |
| STD-REL-18 | Recovery time and data-loss targets (RTO, RPO) are written down | Medium | read the docs | [AWS Well-Architected REL13-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html) |

## DATA Data and transactions

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-DATA-1 | No network call, email, job or file access happens inside a database transaction | High | AP-TX-1 | [GitLab: dangerous transaction example](https://docs.gitlab.com/development/database/transaction_guidelines/#dangerous-example-third-party-api-calls) |
| STD-DATA-2 | Database transactions are short | Medium | AP-TX-5 | [GitLab: transaction speed](https://docs.gitlab.com/development/database/transaction_guidelines/#transaction-speed) |
| STD-DATA-3 | Code using repeatable read or serializable isolation retries the whole transaction on a serialization failure | Medium | AP-TX-7 | [PostgreSQL: serialization failure handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) |
| STD-DATA-4 | All code locks the same rows in the same order | Medium | AP-TX-8 | [PostgreSQL: deadlocks](https://www.postgresql.org/docs/current/explicit-locking.html#LOCKING-DEADLOCKS) |
| STD-DATA-5 | No transaction spans two services or stores; eventual consistency is used and stated | Medium | AP-TX-9, AP-TX-10 | [Microsoft: distributed data management](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/distributed-data-management) |
| STD-DATA-6 | Each piece of data has one owner that writes it; others reach it only through the owner's API or events | Medium | AP-DQ-6, AP-DQ-7 | [Microsoft: data sovereignty](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/data-sovereignty-per-microservice) |
| STD-DATA-7 | Schema changes are split into steps that each work with the previous release | High | AP-DQ-3 | [GitLab: avoiding downtime in migrations](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/) |

## PERF Performance and capacity

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-PERF-1 | Every list that can grow is paginated, with a default and a maximum page size enforced by the server | Medium | AP-DQ-2, AP-API-2 | [Zalando REST #159](https://opensource.zalando.com/restful-api-guidelines/#159); [Google AIP-158](https://google.aip.dev/158); [OWASP API4:2023](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) |
| STD-PERF-2 | Slow or resource-heavy functions are identified and limited, queued or run in the background | Medium | AP-SEC-6 | [ASVS 5.0.0 V15.1.3 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md#v151-secure-coding-and-architecture-documentation); [ASVS 5.0.0 V15.2.2 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md#v152-security-architecture-and-dependencies) |
| STD-PERF-3 | Connection pools and parallel calls to each service have a set limit and a defined behaviour when full | Medium | AP-OPS-6 | [ASVS 5.0.0 V13.1.2 (L3)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x22-V13-Configuration.md#v131-configuration-documentation); [ASVS 5.0.0 V13.2.6 (L3)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x22-V13-Configuration.md#v132-backend-communication-configuration) |
| STD-PERF-4 | No query runs once per row of a list (N+1) | Medium | AP-DQ-1 | [GitLab: QueryRecorder and N+1](https://docs.gitlab.com/development/database/query_recorder/) |
| STD-PERF-5 | Frequent queries are supported by indexes and select only what they need | Medium | AP-DQ-2 | [AWS Well-Architected PERF03-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/perf03-bp04.html) |
| STD-PERF-6 | Cached data has an expiry or invalidation rule that fits how stale it may be | Medium | AP-DQ-4 | [AWS Well-Architected PERF03-BP05](https://docs.aws.amazon.com/wellarchitected/latest/framework/perf03-bp05.html) |
| STD-PERF-7 | A cold or expired cache does not overload what is behind it | Medium | AP-DQ-5 | [Google SRE Book: slow startup and cold caching](https://sre.google/sre-book/addressing-cascading-failures/#slow-startup-and-cold-caching) |
| STD-PERF-8 | Performance under expected peak load has been measured | Medium | read the docs and CI files | [AWS Well-Architected REL07-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel07-bp04.html) |
| STD-PERF-9 | Processes hold no state that a second instance would need | Medium | AP-OPS-2 | [Twelve-Factor VI Processes](https://12factor.net/processes); [AWS Well-Architected REL05-BP06](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp06.html) |

## API API contracts

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-API-1 | Changes to a published API do not break existing clients | High | AP-API-3 | [Zalando REST #106](https://opensource.zalando.com/restful-api-guidelines/#106); [Google AIP-180](https://google.aip.dev/180) |
| STD-API-2 | Clients ignore response fields and values they do not know | Medium | AP-API-4 | [Zalando REST #108](https://opensource.zalando.com/restful-api-guidelines/#108) |
| STD-API-3 | HTTP methods keep their meaning: GET changes nothing, PUT and DELETE are safe to repeat | Medium | AP-API-6 | [Zalando REST #148](https://opensource.zalando.com/restful-api-guidelines/#148); [Zalando REST #149](https://opensource.zalando.com/restful-api-guidelines/#149) |
| STD-API-4 | Errors use one shared format with the matching HTTP status | Low | AP-API-5 | [Zalando REST #176](https://opensource.zalando.com/restful-api-guidelines/#176); [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) |
| STD-API-5 | Unexpected errors return a generic message: no stack trace, query or key | Medium | AP-API-5 | [ASVS 5.0.0 V16.5.1 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v165-error-handling); [Zalando REST #177](https://opensource.zalando.com/restful-api-guidelines/#177) |
| STD-API-6 | The API is described in an OpenAPI specification kept in version control | Low | read the repo | [Zalando REST #101](https://opensource.zalando.com/restful-api-guidelines/#101) |
| STD-API-7 | Hosts and API versions in use are listed, and old ones are retired | Medium | read the docs | [OWASP API9:2023](https://owasp.org/API-Security/editions/2023/en/0xa9-improper-inventory-management/) |

## MNT Maintainability and structure

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-MNT-1 | Business rules are separate from user interface and infrastructure code | Low | AP-ST-2 | [Microsoft: separation of concerns](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles#separation-of-concerns) |
| STD-MNT-2 | Dependencies point toward abstractions and business code, not toward implementation details | Low | AP-ST-1, AP-ST-2 | [Microsoft: dependency inversion](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles#dependency-inversion) |
| STD-MNT-3 | Modules are used through a defined interface, not through their internal state | Low | AP-ST-9 | [Microsoft: encapsulation](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles#encapsulation) |
| STD-MNT-4 | Each module or class has one responsibility | Low | AP-ST-3 | [Microsoft: single responsibility](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles#single-responsibility) |
| STD-MNT-5 | A business rule is defined in one place | Low | AP-ST-8 | [Microsoft: don't repeat yourself](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles#dont-repeat-yourself-dry) |
| STD-MNT-6 | Collaborators are passed in explicitly, not reached through hidden globals | Low | read the code | [Microsoft: explicit dependencies](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles#explicit-dependencies) |
| STD-MNT-7 | A shared function serves callers that change for the same reason, not callers that only look alike | Low | AP-ST-11 | [Microsoft: don't repeat yourself (note)](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles#dont-repeat-yourself-dry) |
| STD-MNT-8 | One name means one thing inside a context, and models are translated at its boundary | Low | AP-ST-10 | [Microsoft: bounded contexts](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles#bounded-contexts) |
| STD-MNT-9 | Code does only what is needed now: no unused options, layers or generic versions | Low | AP-ST-6 | [Google code review guide: complexity](https://google.github.io/eng-practices/review/reviewer/looking-for.html#complexity) |
| STD-MNT-10 | Splitting into services has a stated reason, and each service can change and fail on its own | Medium | AP-ST-4, AP-ST-5 | [AWS Well-Architected REL03-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel03-bp01.html) |
| STD-MNT-11 | Feature flags and their old code are removed when the rollout is done | Low | AP-ST-7 | [GitLab: feature flags](https://docs.gitlab.com/development/feature_flags/) |

## OPS Operability

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-OPS-1 | Settings that differ between environments come from the environment, not from code | Medium | AP-OPS-1 | [Twelve-Factor III Config](https://12factor.net/config) |
| STD-OPS-2 | Logs go to standard output as an event stream | Low | AP-OPS-3 | [Twelve-Factor XI Logs](https://12factor.net/logs) |
| STD-OPS-3 | Log entries say when, where, who and what, in a format that can be correlated | Medium | AP-OPS-3 | [ASVS 5.0.0 V16.2.1 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v162-general-logging); [ASVS 5.0.0 V16.2.4 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md#v162-general-logging) |
| STD-OPS-4 | Processes shut down gracefully and survive sudden death | Medium | read the code | [Twelve-Factor IX Disposability](https://12factor.net/disposability) |
| STD-OPS-5 | A readiness check tells the platform when an instance can take traffic | Medium | read the config | [Kubernetes readiness probe](https://kubernetes.io/docs/concepts/workloads/pods/probes/#readiness-probe) |
| STD-OPS-6 | Latency, traffic, errors and saturation are measured for the application and its dependencies | Medium | AP-OPS-4 | [Google SRE Book: four golden signals](https://sre.google/sre-book/monitoring-distributed-systems/#xref_monitoring_golden-signals); [AWS Well-Architected REL06-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel06-bp01.html) |
| STD-OPS-7 | Every alert needs an action and says what to do | Low | AP-OPS-4 | [AWS Well-Architected OPS06-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops06-bp01.html) |
| STD-OPS-8 | A risky change can be rolled back or switched off, and the way back is tested | Medium | AP-OPS-5 | [AWS Well-Architected OPS04-BP02](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops04-bp02.html); [AWS Well-Architected REL05-BP07](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp07.html) |
| STD-OPS-9 | New infrastructure and paid services have their cost and expected load written down | Low | AP-OPS-7 | [AWS Well-Architected COST05-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost05-bp01.html) |
| STD-OPS-10 | Build, release and run are separate, and every release has a unique id | Medium | read the CI files | [Twelve-Factor V Build, release, run](https://12factor.net/build-release-run) |
| STD-OPS-11 | Development, staging and production use the same type and version of backing services | Low | read the config | [Twelve-Factor X Dev/prod parity](https://12factor.net/dev-prod-parity) |

## SUP Supply chain

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-SUP-1 | No dependency has a known, open vulnerability past the agreed fix time | High | run the audit command | [ASVS 5.0.0 V15.2.1 (L1)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md#v152-security-architecture-and-dependencies); [OpenSSF Scorecard Vulnerabilities](https://github.com/ossf/scorecard/blob/main/docs/checks.md#vulnerabilities) |
| STD-SUP-2 | Dependencies are declared completely and exactly (manifest and lockfile) | Medium | read the repo | [Twelve-Factor II Dependencies](https://12factor.net/dependencies); [OpenSSF Scorecard Pinned-Dependencies](https://github.com/ossf/scorecard/blob/main/docs/checks.md#pinned-dependencies) |
| STD-SUP-3 | A tool or routine keeps dependencies up to date | Medium | read the repo | [OpenSSF Scorecard Dependency-Update-Tool](https://github.com/ossf/scorecard/blob/main/docs/checks.md#dependency-update-tool) |
| STD-SUP-4 | The main branch is protected: changes need review and passing checks | Medium | read the repo settings | [OpenSSF Scorecard Branch-Protection](https://github.com/ossf/scorecard/blob/main/docs/checks.md#branch-protection) |
| STD-SUP-5 | CI tokens have only the permissions they need | Medium | read the CI files | [OpenSSF Scorecard Token-Permissions](https://github.com/ossf/scorecard/blob/main/docs/checks.md#token-permissions) |
| STD-SUP-6 | The build platform produces provenance for released artifacts | Low | read the CI files | [SLSA 1.2 build requirements](https://slsa.dev/spec/v1.2/build-requirements#provenance-generation) |
| STD-SUP-7 | There is an inventory of third-party components (SBOM) | Low | read the repo | [ASVS 5.0.0 V15.1.2 (L2)](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md#v151-secure-coding-and-architecture-documentation); [OWASP Top 10 A03:2025](https://owasp.org/Top10/2025/A03_2025-Software_Supply_Chain_Failures/) |

## UX Accessibility (only with a user interface)

| ID | Criterion | Severity | Signs | Source |
|---|---|---|---|---|
| STD-UX-1 | Everything works with the keyboard alone | Medium | use the page | [WCAG 2.2 SC 2.1.1](https://www.w3.org/TR/WCAG22/#keyboard) |
| STD-UX-2 | Text has a contrast of at least 4.5:1 (3:1 for large text) | Medium | use the page | [WCAG 2.2 SC 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum) |
