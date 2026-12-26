# FIX-3 Design: order total rounded to cents

- Requirements: `requirements.md`; constitution: `docs/constitution.md` v1; status: approved (2026-12-10, no human available; the launching task says to treat it as approved)
- Repos and base commits: `shop` main; branch for the coder: `story/FIX-3`

## Findings

- `src/orders.js:25` sums `price * qty` as floats and `:26` stores the result. This is the only place a total is computed.
- `src/server.js` returns the stored order unchanged on POST and GET, so fixing the stored value fixes both.
- Prices are numbers in currency units; `validate` accepts any `price >= 0`, sub-cent prices included.
- No docs index, knowledge index or design map exists yet.

## Failure modes

| Item | Handling | Test |
|---|---|---|
| Number precision | round the finished sum once | AC-1 and AC-2 tests |
| Large whole-cent totals | `toFixed` leaves them unchanged; `Math.round(x * 100) / 100` does not | AC-2 test, large value |
| Existing behavior | whole-cent totals and stored item prices stay the same | AC-2 test and the existing tests |
| Test hygiene | in-memory unit tests, nothing to close | run under a timeout |

Not applicable: input shape (validation unchanged), interruption, state and concurrency, errors, resources: one pure calculation, inside the existing transaction.

## Options

| Option | Summary | Common practice | Pros | Cons | `assess-change` score |
|---|---|---|---|---|---|
| A | `Number(sum.toFixed(2))` on the finished sum | standard library | one line; changed 0 of 3,000,000 random whole-cent values | exact half cents follow the binary value (1.005 gives 1) | not scored |
| B | `Math.round(sum * 100) / 100` | common idiom | one line | changed 52,566 of the same 3,000,000 values (up to 9e13), which breaks AC-2; overflows near 1e308 | not scored |
| C | integer cents throughout | common for money | no float noise at all | changes the price contract and stored data; beyond the ACs | not scored |

Chosen: A, the smallest option that meets both ACs. No ADR: easy to reverse.

## Approach

In `createOrder`, round the finished sum to two decimals and store it as a number. Round once, after the sum, not per item.

No diagram: one expression changes inside one function; no flow, module or data model changes.

## Contracts

`POST /orders` and `GET /orders/:id`: same shape; `total` stays a JSON number, now rounded to cents.

## Parts

None: a bug fix inside existing code; it adds no capability that could be taken out.

## Data

No schema change. Orders already stored are not rewritten.

## Quality targets (ISO/IEC 25010)

| ID | Characteristic | Target (measurable) | Verified by | Traces to |
|---|---|---|---|---|
| NFR-1 | functional correctness | 3 x 0.10 stores exactly 0.3; whole-cent totals are stored unchanged | the two unit tests | AC-1, AC-2 |

## Security

No new flow, input or trust boundary.

## Research (risky stories only: security, irreversible data, money)

| Question | Answer | Source opened | What it changed here |
|---|---|---|---|
| Which built-in rounding keeps whole-cent values unchanged? | `toFixed(2)` does | none: developer.mozilla.org was unreachable; measured on Node 22.24.0 instead | A chosen over B |

## Resilience and operability

No change. Anti-patterns checked: only TX and ST are close, and neither is triggered (no transaction, module or abstraction is added or widened). AP-ST-12: n/a, bug fix.

## Constraints for the coder

- Change only the total in `createOrder` (ART-1); no new dependency or helper.
- Add unit tests for AC-1 and AC-2 (ART-6), the latter with a large whole-cent total.
- Checks to run, as there is no tester: `npm test`; POST then GET an order over HTTP; confirm the AC-1 test fails without the fix.

## Out of scope

Integer cents, rejecting sub-cent prices, rewriting stored totals, currencies without two decimals.

## Risks

| ID | Risk | Likelihood / impact | Mitigation | Tested by |
|---|---|---|---|---|
| R-1 | With sub-cent prices an exact half cent can round down | low / 1 cent | see Q1 below | not tested |

## Decisions for the human

| ID | Question | Options | Recommendation | Blocks | Answer (verbatim, date) |
|---|---|---|---|---|---|
| Q1 | Should sub-cent prices be handled specially? | leave as is; reject; round half up | leave as is, the ACs don't ask | nothing | no human available; recommended option taken, 2026-12-10 |

## Reviews

- implement-plan review: DESIGN-OK 2026-12-10 · final architecture review: DESIGN-OK final 2026-12-10
