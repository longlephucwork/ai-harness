# Failure modes: find them once, early

Most repeat fix rounds come from cases nobody listed until a later role found them. Walk this list at design time, build for the items that apply, and let the coder and tester work from the same list, so one pass finds most of them. An item that doesn't apply gets one line saying why; skipping silently is how the abort crash and the split-character bug were missed on SEC-3.

- **Input shape**: empty, missing, wrong type, maximum and one over the maximum, duplicate, malformed, huge. Both ways a limit can be hit (declared size and actual stream; first item and the Nth).
- **Interruption**: caller disconnects or aborts midway, timeout, retry, partial write, process restart between two steps.
- **Encoding and format**: multi-byte characters split across chunks or fields, timezone and locale, case, whitespace, number precision.
- **State and concurrency**: two requests at once, repeat of the same request, stale read, ordering.
- **Errors**: every failure path returns the agreed status and body, leaks no internal text or secrets, and leaves no half-done state or open resource.
- **Resources**: memory, handles, connections, and anything a single caller can make grow without bound.
- **Existing behavior**: what must stay the same for valid input, and a test that fails if the fix is removed or weakened (try it: revert the fix on a scratch copy and see the test fail).
- **Test hygiene**: tests close every server, socket and timer they open and run under a timeout, so a leak fails fast instead of hanging the run.
