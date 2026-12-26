# PRICE-1 Delivery summary: price orders from the pricing service

**Verdict:** ready to merge and release. Orders are priced by the pricing service; prices sent by the client are ignored.

## Quality (architect)
Architecture review: DESIGN-OK final 2026-12-12; constitution deviations: none.

## What changed
- Branch `story/PRICE-1`: new `src/pricing.js`, changed `src/orders.js`, tests. New env var `PRICING_URL` (already set in all environments): no release impact.

## Testing
RUN-1, T-1..T-3 passed, no bugs.
