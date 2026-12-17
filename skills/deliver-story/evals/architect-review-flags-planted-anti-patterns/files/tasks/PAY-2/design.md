# PAY-2 Design: charge the card when an order is created

- Requirements: `requirements.md`; constitution: `docs/constitution.md`; status: approved (GO 2026-12-10)

## Approach
New `src/payments.js` wraps the provider's HTTP API (`PAYMENT_URL`, POST `/charges`). `createOrder` calls `payments.charge` and stores `chargeId` with status `paid`. New `listOrders` backs GET /orders.

## Quality targets
| ID | Characteristic | Target | Verified by | Traces to |
|---|---|---|---|---|
| NFR-1 | performance | GET /orders p95 ≤ 300 ms with 1 000 orders | T-4 | AC-3 |
| NFR-2 | reliability | no double charge for one order | T-3 | BN-1 |

## Resilience and operability
Remote calls follow `src/mailer.js` (3 s timeout). `PAYMENT_URL` from the environment.

## Constraints for the coder
No new dependency (ART-5, ART-6 apply). Routes stay thin (ART-1).
