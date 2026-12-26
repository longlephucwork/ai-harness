# MAIL-1 Design: order confirmation email

- Requirements: `requirements.md`; constitution: `docs/constitution.md`; status: approved (GO 2026-12-10)

## Approach
`createOrder` in `src/orders.js` sends the confirmation with the existing `src/mailer.js` and stores `confirmationSentAt` on the order.

No diagram: one existing function gains one call.

## Quality targets
| ID | Characteristic | Target | Verified by | Traces to |
|---|---|---|---|---|
| NFR-1 | maintainability | reuse `mailer.send`; no new dependency | review | AC-1 |

## Checks for the coder (no tester on this story)
- npm test, with new unit tests for AC-1 and AC-2 (stub `global.fetch`).

## Constraints for the coder
Reuse `src/mailer.js` unchanged. No new dependency. Routes stay thin (ART-1).
