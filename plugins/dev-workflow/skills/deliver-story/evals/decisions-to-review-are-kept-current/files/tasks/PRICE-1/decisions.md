# Decisions: PRICE-1

| DEC | Question | Raised by | Status | Choice | Blocks / affects | PC |
|---|---|---|---|---|---|---|
| DEC-1 | Retry the pricing call? | architect | ANSWERED | no retry | NFR-1 | |
| DEC-2 | What happens to an order when the pricing service is down? | architect | SHIFTED-RIGHT | reject with 503 | AC-3 | |

## DEC-1: Retry the pricing call?
- Human answer (verbatim, 2026-12-10): "no, the client retries"

## DEC-2: What happens to an order when the pricing service is down?
- Options: 1. reject with 503 (S) 2. use the last known price from a cache (M: new table, stale prices)
- Decider: architect. Why it fits: selling at a wrong price costs more than a retry.
- Revert plan: add a price cache in `src/pricing.js`; retest T-3.
