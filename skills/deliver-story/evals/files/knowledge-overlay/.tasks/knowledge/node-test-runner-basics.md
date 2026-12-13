---
id: node-test-runner-basics
question: How are tests organised and run in this repo?
tags: [testing, node@20, coder]
applies_to: test/ with node:test, Node >= 20
learned: 2026-11-10
expires: 2027-02-10
status: active
by: coder, story FR-004
renewed: []
---

# How are tests organised and run in this repo?

## Answer

`npm test` runs `node --test test/`; tests import from `node:test` and `node:assert/strict`, one file per module. No test dependencies.

## Evidence

| Source | Date read | Says |
|---|---|---|
| package.json scripts.test | 2026-11-10 | `node --test test/` |
| test/store.test.js | 2026-11-10 | node:test + assert/strict |

## Used by

- FR-004: C-2 tests

## Recheck when

A test framework is added to package.json.
