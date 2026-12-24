#!/usr/bin/env node
/* The other branches from E01 (VI03/VI04): the integral model E03, de Rham E05,
   étale E06, the choices they need, the table of dimensions and the wheel's
   questions. Real pointer events; hooks only read state.
   Usage: node test/branches.mjs [--browser=chromium|webkit] [--port=8092] */
import { act, clickAt, cliArgs, counter, launch, opener, read, renderInfo, same, serve, settle } from './harness.mjs';

const args = cliArgs();
const name = args.browser || 'chromium';
const { ok, done } = counter();
const { url, stop } = await serve(args.port || 8092);
const browser = await launch(name);
const ctx = await browser.newContext({ viewport: { width: 1400, height: 820 } });
const { open, errors } = opener(ctx, url);
const TILES = ['E01', 'E02', 'E03', 'E04', 'M04', 'A05', 'B04'];
const tiles = (p) => p.evaluate((l) => l.map((i) => ATLAS_APP.tilePos(i).map((v) => +v.toFixed(4))).join(' '), TILES);
const off = (p, what) => p.isDisabled(`[data-act="${what}"]`);
const reading = (p) => p.textContent('#insp table.made');

/* From E01: four branches and one comparison; the two spaces are drawn without a floor. */
const page = await open();
await clickAt(page, 'E01');
await settle(page);
const start = await read(page);
const rest = await tiles(page);
const offers = await page.$$eval('#insp .xoffer button', (l) => l.map((b) => b.dataset.act));
ok(offers.join() === 'compare:inclusions,follow:analytify,follow:intmodel,follow:derham,follow:ladic,compare:twist,compare:classifier,compare:langlands:motive', 'E01 offers its classes, four branches and three comparisons', offers);
const drawn = await page.evaluate(() => ['E05', 'E06'].map((i) => [!!ATLAS_APP.platePos(i), !!ATLAS_APP.tilePos(i), ATLAS_APP.onFloor(i)]));
ok(drawn.every(([plate, tile, floor]) => plate && !tile && floor === null), 'E05 and E06 are plates with no tile and no floor', drawn);
ok(await page.evaluate(() => ATLAS_APP.onFloor('M04') === 0 && !ATLAS_APP.parked().includes('M04')), 'a genuine zero keeps its floor');

/* E03: a chosen model, two units in one number, and the way back it really has. */
await act(page, 'follow:intmodel');
const e03 = await read(page);
ok(e03.sel === 'E03' && e03.anchor === 'E01' && /2 = 1 \+ 1/.test(e03.text), 'E03 reads 2 and splits it as 1 + 1', e03.sel);
ok(/generic fiber/i.test(e03.text) && /not unique/.test(e03.text), 'E03 says that its generic fiber is E01 and that the model is a choice');
await act(page, 'return');
await page.waitForFunction(() => ATLAS_APP.state().crossing === null);
await settle(page);

/* E05 and E06 by pointer: same number, visibly different structure. */
await clickAt(page, 'E05');
await settle(page);
const e05 = await read(page);
const made5 = await reading(page);
ok(e05.sel === 'E05' && e05.crossing === 'derham', 'clicking the plate follows it to E05', [e05.sel, e05.crossing]);
ok(/fieldℚ/.test(made5) && /F¹/.test(made5) && /nothing recorded/.test(made5), 'E05 shows ℚ, its filtration and no recorded action', made5);
ok(/contravariant/.test(e05.text), 'pullback is marked contravariant');
ok((await tiles(page)) === rest, 'opening a rank 2 space moves no tile');
await act(page, 'return');
await page.waitForFunction(() => ATLAS_APP.state().crossing === null);
await settle(page);
await clickAt(page, 'arc:ladic');
await settle(page);
const e06 = await read(page);
const made6 = await reading(page);
ok(e06.sel === 'E06' && e06.crossing === 'ladic', 'clicking its arc follows it to E06', [e06.sel, e06.crossing]);
ok(/fieldℚℓ/.test(made6) && /nothing marked/.test(made6) && /Gal/.test(made6), 'E06 shows ℚℓ, no filtration and a Galois action', made6);
ok(/2/.test(await page.textContent('.num.hollow')) && /no floor/.test(e06.text), 'both numbers are printed as ranks, off the ruler');
for (const lane of ['real', 'complex', 'kinddef']) {
  await page.selectOption('#lane', lane);
  await settle(page);
  ok(await page.evaluate(() => ATLAS_APP.onFloor('E06') === null && !!ATLAS_APP.platePos('E06')), 'E06 rests on no floor in the lens ' + lane);
}
await act(page, 'return');
await page.waitForFunction(() => ATLAS_APP.state().crossing === null);
await settle(page);
const home = await read(page);
const rested = await tiles(page);
ok(same(home.pose, start.pose) && rested === rest, 'returning restores the view and every floor', [home.pose, start.pose, rested, rest]);

/* Choices: each one disables exactly what needs it. */
await act(page, 'choice:model');
ok((await off(page, 'follow:intmodel')) && !(await off(page, 'follow:analytify')) && !(await off(page, 'follow:derham')) && !(await off(page, 'follow:ladic')),
  'without a model over ℤ only E03 is closed');
await act(page, 'choice:model');
await act(page, 'choice:embedding');
ok((await off(page, 'follow:analytify')) && !(await off(page, 'follow:intmodel')) && !(await off(page, 'follow:derham')) && !(await off(page, 'follow:ladic')),
  'without ℚ ⊂ ℂ only analytification is closed');
await act(page, 'follow:derham');
const gone = await read(page);
ok(/Gone\. It needs/.test(gone.text) && (await page.isVisible('.natural.gone')) && gone.sel === 'E05', 'E05 stays, its comparison with Betti is gone', gone.sel);
const link = new URL(page.url()).hash;
await act(page, 'choice:embedding');
ok(!(await page.$('.natural.gone')) && /Betti/.test((await read(page)).text), 'supplying the embedding brings the comparison back');
await page.close();

/* The same state from a link, and a table that stays open while the lens changes. */
const deep = await open(link);
const d = await read(deep);
ok(d.sel === 'E05' && d.withheld.join() === 'embedding' && (await deep.isVisible('.natural.gone')), 'a link carries the choice that was set aside', link);
await deep.click('details[data-key="table"] summary');
await deep.selectOption('#lane', 'complex');
await settle(deep);
const rows = await deep.$$eval('details[data-key="table"][open] tbody tr', (l) => l.map((r) => [...r.querySelectorAll('td')].map((c) => c.textContent)).filter((r) => r.length));
const has = (id, what, v) => rows.some((r) => r[0] === id && what.test(r[1] + r[3]) && r[2] === String(v));
ok(rows.length === 14, 'the table of dimensions stays open and lists 14 rows', rows.length);
ok(has('E03', /whole surface.*Krull/, 2) && has('E03', /relative/, 1) && rows.some((r) => r[0] === 'E04'), 'it sets total 2 beside relative 1, and the stack E04', rows.filter((r) => r[0] === 'E03' || r[0] === 'E04'));
await deep.close();

/* The wheel changes the question, never an answer or a measurement. */
const wheel = await open('#anchor=E01&focus=E01');
const floorsBefore = await tiles(wheel);
await wheel.click('#viewWheel');
await settle(wheel);
const asked = () => wheel.$$eval('.askrow', (l) => l.map((r) => r.textContent));
const q0 = await asked();
await wheel.click('#wPlus').catch(() => wheel.keyboard.press(']'));
await wheel.waitForFunction((was) => { const now = [...document.querySelectorAll('.askrow')].map((r) => r.textContent).join(); return now && now !== was; }, q0.join(), { timeout: 8000 });
const q1 = await asked();
ok(q0.length === 3 && q1.length === 3 && q0.join() !== q1.join(), 'one click changes which three principles are asked about', [q0.length, q1.length]);
ok(q1.filter((r) => q0.includes(r)).length === 2, 'the two principles still in view keep their answers word for word');
await wheel.evaluate(() => ATLAS_APP.setTheta(1.5));
await wheel.waitForFunction(() => /Between reading positions/.test(document.querySelector('.ask')?.textContent ?? ''), null, { timeout: 5000 });
ok((await asked()).length === 0, 'between detents the wheel reads nothing');
let blocked = false;
for (const k of [0, 1, 2, 3, 4]) {
  await wheel.evaluate((t) => ATLAS_APP.setTheta(t), k);
  await wheel.waitForFunction(() => document.querySelectorAll('.askrow').length === 3, null, { timeout: 5000 });
  blocked ||= (await asked()).some((r) => /open: CLM-0059/.test(r));
}
ok(blocked, 'a blocked claim is shown as open, with its reason');
await wheel.click('#viewScaffold');
await settle(wheel);
ok((await tiles(wheel)) === floorsBefore, 'no tile moved while the wheel turned');
await wheel.close();

/* A narrow stage, and the preview switched off. */
const tall = await open('#anchor=E01&focus=E06&crossing=ladic');
await tall.setViewportSize({ width: 820, height: 1180 });
await settle(tall);
const free = await tall.evaluate(() => ({ edge: document.querySelector('#side').getBoundingClientRect().left, x: ['E01', 'E06'].map((i) => ATLAS_APP.screenPos(i)[0]) }));
ok(free.x.every((v) => v > 0 && v < free.edge - 10), 'portrait: start and plate stay clear of the inspector', free);
await tall.setViewportSize({ width: 1400, height: 820 });
await tall.uncheck('#previewOn');
await settle(tall);
const o = await read(tall);
ok(o.crossing === null && o.sel === 'E01' && !/Follow|Choices you supply/.test(o.text) && (await tall.evaluate(() => !ATLAS_APP.platePos('E05') && !ATLAS_APP.platePos('E06'))), 'preview off removes plates, offers and choices');
await tall.check('#previewOn');

/* Walking every branch again must not grow the scene. */
const cycle = async () => {
  for (const id of ['intmodel', 'derham', 'ladic']) {
    await tall.click(`[data-act="follow:${id}"]`);
    if (id === 'derham') { await tall.click('[data-act="choice:embedding"]'); await tall.click('[data-act="choice:embedding"]'); }
    await tall.click('[data-act="return"]');
    await tall.waitForFunction(() => ATLAS_APP.state().crossing === null);
  }
};
await cycle();
await settle(tall);
const m0 = await renderInfo(tall);
for (let i = 0; i < 4; i++) await cycle();
await settle(tall);
const m1 = await renderInfo(tall);
ok(m1.geometries <= m0.geometries && m1.textures <= m0.textures, 'four more rounds leave no geometry or texture behind', [m0, m1]);

ok(errors.length === 0, 'zero page errors', errors.join(' | '));
await browser.close();
stop();
process.exit(done(name + ' branches'));
