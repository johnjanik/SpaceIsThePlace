#!/usr/bin/env node
/* The first E01 walkthrough (VI03/VI04): select E01, follow analytification to
   E02, read it as complex and as real, return. Uses real pointer, wheel and
   keyboard events; hooks only read state.
   Usage: node test/walkthrough.mjs [--browser=chromium|webkit] [--port=8091] */
import { cliArgs, counter, launch, serve, settle } from './harness.mjs';

const args = cliArgs();
const name = args.browser || 'chromium';
const { ok, done } = counter();
const { url, stop } = await serve(args.port || 8091);
const browser = await launch(name);
const ctx = await browser.newContext({ viewport: { width: 1400, height: 820 } });
const errors = [];
const open = async (hash = '') => {
  const p = await ctx.newPage();
  p.on('pageerror', (e) => errors.push(e.message));
  await p.goto(url + hash);
  await p.waitForFunction(() => window.ATLAS_APP?.ready, null, { timeout: 30000 });
  await p.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  await settle(p);
  return p;
};
const read = (p) => p.evaluate(() => ({
  ...ATLAS_APP.state(), pose: ATLAS_APP.pose(), ruler: ATLAS_APP.ruler(), floors: ATLAS_APP.floors(), parked: ATLAS_APP.parked().length,
  e01: ATLAS_APP.onFloor('E01'), e02: ATLAS_APP.onFloor('E02'), text: document.querySelector('#insp').textContent, live: document.querySelector('#live').textContent,
}));
const act = async (p, what) => { await p.click(`[data-act="${what}"]`); await settle(p); };
const clickAt = async (p, id) => { const [x, y] = await p.evaluate((i) => ATLAS_APP.screenPos(i), id); await p.mouse.click(x, y); };
const near = (a, b) => a.length === b.length && a.every((v, i) => Math.abs(v - b[i]) < 1e-9);
const same = (a, b) => near(a.p, b.p) && near(a.r, b.r) && Math.abs(a.s - b.s) < 1e-9;

/* 1. Select E01 on floor 1, then look at it from a pose of our own. */
const page = await open();
await clickAt(page, 'E01');
await page.mouse.move(300, 760);
await page.mouse.down();
await page.mouse.move(370, 735, { steps: 5 });
await page.mouse.up();
await page.mouse.wheel(0, -160);
await settle(page);
const start = await read(page);
ok(start.sel === 'E01' && start.anchor === 'E01' && start.crossing === null, '1 pointer selects E01', start.sel);
ok(start.e01 === 1 && start.e02 === 2, '1 E01 rests on floor 1, E02 on floor 2', [start.e01, start.e02]);
ok(Math.abs(start.pose.r[1]) > 0.1 && start.pose.s > 1.05, '1 the view was really turned and zoomed', start.pose);
ok(/Follow analytification to E02/.test(start.text), '1 the card offers the crossing');

/* 2. Follow analytification. */
await act(page, 'follow:analytify');
const there = await read(page);
ok(there.sel === 'E02' && there.anchor === 'E01' && there.crossing === 'analytify', '2 focus moves to E02, E01 stays the anchor', there);
ok(same(there.pose, start.pose) && there.lane === start.lane, '2 following moves neither camera nor lens');
ok(/two different objects/.test(there.text) && /E_ℂ/.test(there.text), '2 the card names both objects and the intermediate curve');
ok(['What stayed the same?', 'What changed?', 'What was lost?', 'What would lead back?'].every((q) => there.text.includes(q)), '2 all four crossing questions are answered');
ok(/preview · signature unreviewed/.test(there.text) && /0 of 6 claims accepted/.test(there.text), '2 marked as a preview with nothing accepted');

/* 3 and 4. Switch the lens, watch E02 change floors against a fixed ruler. */
const y = (p) => p.evaluate(() => ATLAS_APP.tilePos('E02')[1]);
const yReal = await y(page);
await act(page, 'lane:complex');
const cx = await read(page);
const yComplex = await y(page);
ok(cx.lane === 'complex' && cx.e02 === 1, '3 complex: E02 rests on floor 1', cx.e02);
ok(cx.e01 === null && /E01: no|parked/.test(cx.text) && /scheme over ℚ/.test(cx.text), '3 complex: E01 has no floor and the card says why');
ok(JSON.stringify(cx.ruler) === JSON.stringify(there.ruler) && cx.floors.length === 1, '3 the ruler holds although the lens uses one floor', [cx.ruler.length, cx.floors]);
ok(yReal - yComplex > 0.05, '3 E02 visibly descended', [yReal, yComplex]);
ok(/moved from floor 2 to floor 1/.test(cx.live) && /The object is the same/.test(cx.live), '3 the move is announced', cx.live);
await page.focus('#side #viewScaffold');
await page.keyboard.press('[');
await settle(page);
const re = await read(page);
ok(re.lane === 'real' && re.e02 === 2 && /moved from floor 1 to floor 2/.test(re.live), '4 real, by keyboard: E02 returns to floor 2', [re.lane, re.e02, re.live]);
ok(Math.abs((await y(page)) - yReal) < 1e-3, '4 the same floor 2 it started from');
await page.mouse.move(300, 760);
await page.mouse.down();
await page.mouse.move(180, 700, { steps: 5 });
await page.mouse.up();
ok(!same((await read(page)).pose, start.pose), '4 the reader looks around meanwhile');

/* 5. Return with the original context. */
await act(page, 'return');
await page.waitForFunction(() => ATLAS_APP.state().crossing === null);
await settle(page);
const back = await read(page);
ok(back.sel === 'E01' && back.anchor === 'E01' && back.lane === start.lane && back.view === start.view, '5 returned to E01 in the original lens', back);
ok(same(back.pose, start.pose), '5 the original camera is back exactly', [back.pose, start.pose]);
ok(back.e01 === 1 && back.e02 === 2 && back.parked === start.parked && back.text === start.text, '5 same floors, gutter and card as before');

/* Browser history runs the same walk. */
await page.goForward();
await page.waitForFunction(() => ATLAS_APP.state().crossing === 'analytify');
await settle(page);
const fwd = await read(page);
ok(fwd.sel === 'E02' && fwd.lane === 'real', 'browser Forward reopens the crossing in its last lens', [fwd.sel, fwd.lane]);
await page.goBack();
await page.waitForFunction(() => ATLAS_APP.state().crossing === null);
await settle(page);
ok(same((await read(page)).pose, start.pose), 'browser Back returns exactly too');

/* Keyboard only, from the search box. */
await page.keyboard.press('Escape');
await page.keyboard.press('/');
await page.keyboard.type('E01');
await page.keyboard.press('Enter');
await page.focus('[data-act="follow:analytify"]');
await page.keyboard.press('Enter');
await settle(page);
await page.focus('[data-act="lane:complex"]');
await page.keyboard.press('Enter');
await settle(page);
const kb = await read(page);
ok(kb.e02 === 1 && (await page.evaluate(() => document.activeElement?.dataset.act)) === 'lane:complex', 'keyboard: the lens button keeps focus after the card redraws', kb.e02);
await page.evaluate(() => document.activeElement.blur());
await page.keyboard.press('b');
await page.waitForFunction(() => ATLAS_APP.state().crossing === null);
ok((await read(page)).sel === 'E01', 'keyboard: b returns');
await clickAt(page, 'arc:analytify'); // mid-flight on purpose: a pick must not freeze the arc's bounds
await page.evaluate(() => ATLAS_APP.state().crossing && ATLAS_APP.returnToStart());
await page.waitForFunction(() => ATLAS_APP.state().crossing === null);
await page.evaluate(() => ATLAS_APP.select('E01'));
await settle(page);

/* The arc itself is an entrance; so are the crossing's own tiles. */
await clickAt(page, 'arc:analytify');
await settle(page);
ok((await read(page)).sel === 'E02', 'clicking the blue arc follows it');
await clickAt(page, 'E01');
const look = await read(page);
ok(look.sel === 'E01' && look.crossing === 'analytify', 'clicking E01 looks back without leaving the crossing');
await clickAt(page, 'E04');
const left = await read(page);
ok(left.sel === 'E04' && left.crossing === null && left.anchor === 'E04', 'clicking an unrelated tile starts over there', left);

/* Other views keep their own pose. */
await page.evaluate(() => ATLAS_APP.select('E01'));
await act(page, 'follow:analytify');
const p1 = (await read(page)).pose;
await page.click('#viewWorlds');
ok(/Return to E01/.test((await read(page)).text), 'Worlds still offers the return');
await page.click('#viewScaffold');
ok(same((await read(page)).pose, p1), 'coming back to the scaffold restores its pose');
await page.close();

/* Links: a good one with no history behind it, and bad ones. */
const deep = await open('#anchor=E01&focus=E02&crossing=analytify&lane=complex');
const d = await read(deep);
ok(d.sel === 'E02' && d.e02 === 1 && d.ruler.length === 10, 'a link opens inside the crossing', [d.sel, d.e02, d.ruler.length]);
await act(deep, 'return');
await settle(deep);
const dr = await read(deep);
ok(dr.sel === 'E01' && dr.lane === 'kinddef' && dr.e01 === 1, 'returning without history lands on E01 in the default lens', dr);
await deep.close();
for (const [hash, why] of [['#anchor=E01&focus=E02&crossing=teleport', /no crossing teleport/], ['#anchor=E99', /no record E99/]]) {
  const bad = await open(hash);
  const b = await read(bad);
  ok(why.test(b.text) && b.crossing === null && b.floors.length === 10, 'a bad link says why and lands safely: ' + hash, b.text.slice(0, 120));
  await bad.close();
}

/* A narrow stage, as on an iPad in portrait, must keep both ends clear of the inspector. */
const tall = await open('#anchor=E01&focus=E02&crossing=analytify&lane=complex');
await tall.setViewportSize({ width: 820, height: 1180 });
await settle(tall);
const free = await tall.evaluate(() => ({ edge: document.querySelector('#side').getBoundingClientRect().left, x: ['E01', 'E02'].map((i) => ATLAS_APP.screenPos(i)[0]) }));
ok(free.x.every((v) => v > 0 && v < free.edge - 10), 'portrait: both ends stay visible beside the inspector', free);
await tall.close();

/* Switches: without the preview the older viewer is all there. */
const off = await open('#anchor=E01&focus=E02&crossing=analytify');
await off.uncheck('#previewOn');
await settle(off);
const o = await read(off);
ok(o.crossing === null && o.sel === 'E01' && !/Follow/.test(o.text) && /Structure/.test(o.text), 'preview off closes the crossing and removes its offers');
await off.selectOption('#lane', 'complex');
await settle(off);
ok(JSON.stringify((await read(off)).ruler) === '[1]', 'preview off keeps the original floor behaviour');
await off.selectOption('#lane', 'kinddef');
await off.check('#previewOn');
await off.check('#acceptedOnly');
ok(await off.isDisabled('[data-act="follow:analytify"]') && /not accepted yet/.test((await read(off)).text), 'accepted-only shows the offer as unavailable, with the reason');
await off.uncheck('#acceptedOnly');

/* Repeating the walk must not grow the scene. */
const info = () => off.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r(ATLAS_APP.renderInfo())))));
const cycle = async () => {
  await off.click('[data-act="follow:analytify"]');
  await off.click('[data-act="lane:complex"]');
  await off.click('[data-act="lane:real"]');
  await off.click('[data-act="return"]');
  await off.waitForFunction(() => ATLAS_APP.state().crossing === null);
};
await cycle();
await settle(off);
const m0 = await info();
for (let i = 0; i < 8; i++) await cycle();
await settle(off);
const m1 = await info();
ok(m1.geometries <= m0.geometries && m1.textures <= m0.textures, 'eight more walks leave no geometry or texture behind', [m0, m1]);

ok(errors.length === 0, 'zero page errors', errors.join(' | '));
await browser.close();
stop();
process.exit(done(name + ' walkthrough'));
