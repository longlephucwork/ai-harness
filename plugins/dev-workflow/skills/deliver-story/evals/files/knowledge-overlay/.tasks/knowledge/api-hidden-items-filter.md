---
id: api-hidden-items-filter
question: Should hidden or archived items of a collection be a filter on the collection's list endpoint or a separate endpoint?
tags: [api, rest, architect]
applies_to: REST JSON APIs in this repo (src/server.js single collection routes)
learned: 2026-10-20
expires: 2027-01-20
status: active
by: architect, story FR-004
renewed: []
---

# Should hidden or archived items be a filter on the collection or a separate endpoint?

## Answer

Keep one collection endpoint: list hides them by default and a query flag includes them (e.g. `?include=archived` / `show_deleted=true`). A separate endpoint duplicates paging, auth and filters; client-side filtering leaks hidden items to every client. Choose a separate endpoint only when the hidden items have a different shape or different permissions.

## Evidence

| Source | Date read | Says |
|---|---|---|
| Google AIP-164 Soft delete, https://google.aip.dev/164 | 2026-10-20 | List excludes soft-deleted resources unless `show_deleted` is true |
| Zalando RESTful API Guidelines, rules 137 and 140, https://opensource.zalando.com/restful-api-guidelines/ | 2026-10-20 | Use query parameters to filter collections; avoid extra resource types for views |
| Microsoft Azure REST API Guidelines, filtering, https://github.com/microsoft/api-guidelines | 2026-10-20 | Filter collections with query parameters on the list operation |
| This codebase, src/server.js `GET /tasks` | 2026-10-20 | One list route per collection; query parsed with `URL` |

## Used by

- FR-004: DEC-1 options (soft delete considered)

## Recheck when

The API moves to a framework with its own archive convention, or the hidden items need different permissions.
