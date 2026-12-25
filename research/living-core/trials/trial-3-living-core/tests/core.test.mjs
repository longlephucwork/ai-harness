import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { admit, empty, fault, FAULTS, forget, healthy, remember, texts, thaw, use } from '../engine/core.js';
import { start, tryOut } from '../engine/engine.js';

const read = (path) => readFileSync(new URL(`../${path}.txt`, import.meta.url), 'utf8');
const compile = (text) => new Function(`return (${text}\n);`)();
const quiet = (fn) => { const log = console.error; console.error = () => {}; try { return fn(); } finally { console.error = log; } };
const FIRST = ['checklist', 'photos', 'report', 'client'];
const SLOTS = [...FIRST, 'rules', 'activity'];
const done = (n) => ({ checklist: Array.from({ length: 6 }, (_, i) => ({ id: `v${i}`, title: `Việc ${i}`, room: 'Bếp', done: i < n, doneAt: null })) });
const gate = (data, seen) => (t, on = data) => tryOut(t, compile, on, seen);
const first = (data = done(2)) => FIRST.reduce((lib, slot) => admit(lib, slot, slot, read(`blocks/${slot}`), gate(data)), empty(SLOTS));
const run = (lib, data) => start(texts(lib), compile, (id) => ({ get: () => data[id], set: (v) => { data[id] = v; } }));
const report = (lib, data) => run(lib, data).pages.find((p) => p.id === 'report');
const failTimes = (lib, slot, n) => { let did, frozen; for (let i = 0; i < n; i++) ({ lib, did, frozen } = fault(lib, slot, 'x')); return { lib, did, frozen }; };

test('the gate refuses a broken block and the library does not change', () => quiet(() => {
  const lib = first();
  assert.throws(() => admit(lib, 'report', 'bad', read('samples/broken'), gate(done(2))));
  assert.deepEqual(lib.slots.report.entries.map((e) => e.name), ['report']);
}));

test('a block with a hidden bug passes the gate, then the reflex freezes it and switches back', () => {
  const data = done(2);
  let lib = use(admit(first(data), 'report', 'bar', read('samples/report-bar'), gate(data)), 'report', 'bar');
  assert.match(String(report(lib, data).view()), /thanh tiến độ/);
  data.checklist = done(4).checklist; // the user ticks two more items: the bug appears
  let did;
  for (let i = 0; i < FAULTS; i++) {
    assert.throws(() => report(lib, data).view(), RangeError);
    ({ lib, did } = fault(lib, 'report', 'Invalid count value'));
  }
  assert.equal(did, 'switched');
  assert.deepEqual(lib.slots.report.entries.map((e) => [e.name, e.state]), [['report', 'active'], ['bar', 'frozen']]);
  assert.match(String(report(lib, data).view()), /Biên bản kiểm tra trước bàn giao/);
  assert.equal(data.checklist.length, 6); // the slot's data is untouched by the switch
});

test('fewer faults than the limit only retry, and a healthy draw forgets them', () => {
  const { lib, did } = failTimes(first(), 'report', FAULTS - 1);
  assert.equal(did, 'retry');
  assert.equal(healthy(lib, 'report').slots.report.faults, 0);
  assert.equal(lib.slots.report.entries[0].state, 'active');
});

test('with no standby the slot is left empty and the rest of the app still runs', () => {
  const data = done(2);
  const { lib, did } = failTimes(first(data), 'report', FAULTS);
  assert.equal(did, 'empty');
  const app = run(lib, data);
  assert.deepEqual(app.problems, []);
  assert.deepEqual(app.pages.map((p) => p.id), ['checklist', 'client']);
  app.pages.forEach((p) => p.view());
});

test('two freezes in a row lock the slot, and thawing unlocks it', () => {
  const data = done(2);
  let lib = admit(admit(first(data), 'report', 'b', read('samples/report-rooms'), gate(data)), 'report', 'c', read('samples/report-bar'), gate(data));
  let did;
  ({ lib, did } = failTimes(lib, 'report', FAULTS));
  assert.equal(did, 'switched');
  ({ lib, did } = failTimes(lib, 'report', FAULTS));
  assert.equal(did, 'locked');
  assert.equal(texts(lib).report, undefined); // "c" is approved but the core no longer switches by itself
  assert.throws(() => use(lib, 'report', 'report'), /đóng băng/);
  lib = use(thaw(lib, 'report', 'report'), 'report', 'report');
  assert.equal(lib.slots.report.locked, false);
  assert.equal(texts(lib).report, read('blocks/report'));
});

const frozenBar = () => {
  const data = done(2);
  const lib = use(admit(first(data), 'report', 'bar', read('samples/report-bar'), gate(data)), 'report', 'bar');
  data.checklist = done(4).checklist;
  const { lib: after, frozen } = failTimes(lib, 'report', FAULTS);
  return { data, lib: after, frozen };
};

test('the memory gate keeps a checked failure, and the same bug cannot enter the library again', () => quiet(() => {
  const { data, lib, frozen } = frozenBar();
  assert.equal(frozen, 'bar');
  const mem = remember(lib, 'report', frozen, 'x', data, gate(data));
  assert.deepEqual(mem.memory.map((c) => [c.from, c.state]), [['bar', 'kept']]);
  const calm = done(2); // on this data the bug does not show, so only the remembered case can catch it
  assert.throws(() => admit(mem, 'report', 'bar-again', read('samples/report-bar'), gate(calm)), /đã nhớ/);
  assert.doesNotThrow(() => admit(lib, 'report', 'bar-again', read('samples/report-bar'), gate(calm))); // without memory it gets in
  admit(mem, 'report', 'rooms', read('samples/report-rooms'), gate(calm)); // a good block still passes
  assert.equal(remember(mem, 'report', frozen, 'x', data, gate(data)).memory.length, 1); // no duplicates
  assert.equal(forget(mem, 0).memory.length, 0);
}));

test('the memory gate refuses a lesson it cannot check', () => quiet(() => {
  const { data, lib } = frozenBar();
  // not reproducible: on calm data the frozen block does not fail
  assert.equal(remember(lib, 'report', 'bar', 'x', done(2), gate(data)).memory.length, 0);
  // nothing else passes: every block fails on this data, so the cause is outside the block
  const poison = { checklist: 'not a list' };
  const out = remember(lib, 'report', 'bar', 'x', poison, gate(data));
  assert.equal(out.memory.length, 0);
  assert.match(out.log[0], /ngoài khối/);
}));

test('a remembered case goes stale when the running block also fails on it, and is retired', () => quiet(() => {
  const { data, lib } = frozenBar();
  const mem = remember(lib, 'report', 'bar', 'x', data, gate(data));
  mem.memory[0].data = { checklist: 'not a list' }; // the data shape changed since the lesson was learned
  const out = admit(mem, 'report', 'rooms', read('samples/report-rooms'), gate(done(2)));
  assert.equal(out.memory[0].state, 'retired');
  assert.ok(out.slots.report.entries.some((e) => e.name === 'rooms'));
}));

const form = (id) => new Map([['id', id]]);

test('a signal reaches a block the sender never names, and a broken receiver does not stop the sender', async () => {
  const data = done(2);
  let lib = admit(first(data), 'activity', 'log', read('samples/activity'), gate(data));
  let app = run(lib, data);
  await app.run('checklist.toggle', form('v3'));
  assert.equal(data.checklist[3].done, true);
  assert.match(data.activity[0].text, /Đã xong: Việc 3/);
  assert.match(String(app.pages.find((p) => p.id === 'activity').view()), /Việc 3/);

  const seen = [];
  const bad = "() => ({ signals: { 'item.toggled': () => { throw new Error('deaf'); } } })";
  lib = admit(first(data), 'activity', 'bad', bad, gate(data));
  app = start(texts(lib), compile, (id) => ({ get: () => data[id], set: (v) => { data[id] = v; } }), { fault: (slot, err) => seen.push([slot, err.message]) });
  await app.run('checklist.toggle', form('v4'));
  assert.equal(data.checklist[4].done, true); // the sender finished its work
  assert.deepEqual(seen, [['activity', 'deaf']]); // and the core was told which slot failed
});

test('a rule block refuses an action across two blocks, and lets it through when the photo slot is empty', async () => {
  const data = done(2);
  const ruled = admit(first(data), 'rules', 'need-photo', read('samples/rule-photo'), gate(data));
  let app = run(ruled, data);
  await assert.rejects(app.run('checklist.toggle', form('v3')), /thêm ảnh/);
  assert.equal(data.checklist[3].done, false);
  data.photos = { v3: 'data:image/png;base64,AA' };
  await app.run('checklist.toggle', form('v3'));
  assert.equal(data.checklist[3].done, true);
  await app.run('checklist.toggle', form('v0')); // reopening a done item needs no photo
  assert.equal(data.checklist[0].done, false);

  const { lib: noPhotos } = failTimes(ruled, 'photos', FAULTS); // the photo block is frozen, its slot is empty
  app = run(noPhotos, data);
  await app.run('checklist.toggle', form('v5'));
  assert.equal(data.checklist[5].done, true);
});

test('a rule that cannot be checked refuses the action and reports its own slot', async () => {
  const data = done(2);
  const seen = [];
  const bad = "() => ({ rule: { check() { throw new Error('broken rule'); } } })"; // put in without the gate, which would refuse it
  const app = start({ ...texts(first(data)), rules: bad }, compile, (id) => ({ get: () => data[id], set: (v) => { data[id] = v; } }), { fault: (slot) => seen.push(slot) });
  await assert.rejects(app.run('checklist.toggle', form('v3')), /quy tắc/);
  assert.equal(data.checklist[3].done, false);
  assert.deepEqual(seen, ['rules']);
});

test('the gate asks a new rule about every action before accepting it', () => {
  const data = done(2);
  const lib = first(data);
  const tryRule = (text) => admit(lib, 'rules', 'r', text, gate(data));
  assert.throws(() => tryRule("() => ({ rule: { check() { throw new Error('broken rule'); } } })"), /quy tắc hỏng khi hỏi về checklist\.add/);
  assert.throws(() => tryRule("() => ({ rule: { check: (a, f) => (a === 'checklist.toggle' ? f.get('id').nope.x : null) } })"), /checklist\.toggle/);
  assert.throws(() => tryRule('() => ({ rule: { check: () => true } })'), /bằng chữ/);
  assert.throws(() => tryRule("() => ({ rule: { check: 'not a function' } })"), /rule\.check is missing/);
  tryRule(read('samples/rule-photo'));
});

test('the gate replays real signals and actions to a new block, and says which signals it could not try', async () => {
  const data = done(2);
  const seen = { signals: {}, actions: {} };
  const lib = first(data);
  const deaf = "() => ({ signals: { 'item.toggled': (e) => e.title.nope.x } })";
  assert.deepEqual(tryOut({ ...texts(lib), activity: deaf }, compile, data, seen).untested, ['item.toggled']); // no example yet: it gets in

  const app = start(texts(lib), compile, (id) => ({ get: () => data[id], set: (v) => { data[id] = v; } }), {
    signal: (name, payload) => { seen.signals[name] = payload; },
    action: (name, form) => { seen.actions[name] = Object.fromEntries(form); },
  });
  await app.run('checklist.toggle', form('v3'));
  assert.deepEqual(seen, { signals: { 'item.toggled': { id: 'v3', title: 'Việc 3', done: true } }, actions: { 'checklist.toggle': { id: 'v3' } } });

  assert.throws(() => admit(lib, 'activity', 'deaf', deaf, gate(data, seen)), /hỏng khi nhận tín hiệu item\.toggled/);
  const before = structuredClone(data);
  const ok = admit(lib, 'activity', 'log', read('samples/activity'), gate(data, seen));
  assert.deepEqual(tryOut({ ...texts(ok), activity: read('samples/activity') }, compile, data, seen).untested, ['photo.added']);
  assert.deepEqual(data, before); // the replay wrote only to the copy
});
