# FIX-3 Requirements: order total has float noise

- AC-1 The order total is rounded to cents: 3 items at 0.10 give a stored total of 0.3, not 0.30000000000000004.
- AC-2 Totals that are already whole cents don't change.
