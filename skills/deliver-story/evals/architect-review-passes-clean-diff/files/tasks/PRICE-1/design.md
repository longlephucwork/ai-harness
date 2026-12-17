# PRICE-1 Design: price orders from the pricing service

- Requirements: `requirements.md`; constitution: `docs/constitution.md`; status: approved (GO 2026-12-10)

## Approach
New `src/pricing.js` wraps the pricing service (`PRICING_URL`, GET `/prices?skus=a,b`), one batched call per order. `createOrder` validates, fetches the prices, then stores the order in the existing transaction.

## Quality targets
| ID | Characteristic | Target | Verified by | Traces to |
|---|---|---|---|---|
| NFR-1 | reliability | pricing call times out after 2 s; no retry (the client retries) | T-3 | AC-3 |
| NFR-2 | security | client-sent prices are never used | T-1 | AC-1 |

## Resilience and operability
2 s timeout, no retry, 503 on failure. `PRICING_URL` from the environment.

## Constraints for the coder
No new dependency. Routes stay thin (ART-1). The item `price` field becomes optional input and is ignored.
