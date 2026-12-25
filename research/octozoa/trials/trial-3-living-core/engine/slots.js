// What each slot promises, whatever block fills it. The gate runs these on small fixed data, so a block that draws
// without failing but shows a wrong result is refused too. They belong to the slot, not to a block.
// shortcut: fixed data cannot cover every case (a bug that needs four finished items still gets in); the reflex and the memory gate cover the rest.
import { start } from './engine.js';

const item = (id, title, room, done) => ({ id, title, room, done, doneAt: done ? 1 : null });
const MIXED = [item('a', 'Sơn tường', 'Bếp', true), item('b', 'Lắp <đèn> & công tắc', 'Bếp', false), item('c', 'Khoá cửa', 'Phòng ngủ', false)];
const escaped = (text) => text.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const count = (page, text) => page.split(text).length - 1;
const states = (page, word) => (page.match(new RegExp(`<small>[^<]*${word}</small>`, 'g')) ?? []).length;

// The report slot's page marks each item as <strong>title</strong> and its state inside <small>.
const report = (name, items) => ({
  name,
  data: { checklist: items },
  ok: (page) =>
    items.every((i) => count(page, `<strong>${escaped(i.title)}</strong>`) === 1) &&
    states(page, 'Đã xong') === items.filter((i) => i.done).length &&
    states(page, 'Chưa xong') === items.filter((i) => !i.done).length,
});
export const SLOT_TESTS = {
  report: [
    report('ghi đủ mọi việc, mỗi việc một lần, đúng việc nào xong và việc nào chưa', MIXED),
    report('vẽ được khi chưa có việc nào', []),
    report('ghi đúng khi mọi việc đã xong', MIXED.map((i) => ({ ...i, done: true, doneAt: 1 }))),
    { name: 'tên việc không chen được mã vào trang', data: { checklist: MIXED }, ok: (page) => !page.includes('<đèn>') },
  ],
};

/** Runs the tests of every slot that is filled in `texts`. Throws on the first one that fails. */
export function checkSlots(texts, compile, tests = SLOT_TESTS) {
  for (const [slot, list] of Object.entries(tests)) {
    if (!Object.hasOwn(texts, slot)) continue;
    for (const t of list) {
      const data = structuredClone(t.data);
      const app = start(texts, compile, (id) => ({ get: () => data[id], set: (value) => { data[id] = value; } }));
      let page;
      try {
        page = String(app.pages.find((p) => p.id === slot).view());
      } catch (err) {
        throw new Error(`${slot}: hỏng ở phép thử của khe "${t.name}": ${err.name}`);
      }
      if (!t.ok(page)) throw new Error(`${slot}: không đạt phép thử của khe "${t.name}"`);
    }
  }
}
