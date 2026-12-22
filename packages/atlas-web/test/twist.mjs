#!/usr/bin/env node
/* The twist comparison (VI05): two fixed curves, one observation at a time.
   Real pointer and keyboard events; hooks only read state.
   Usage: node test/twist.mjs [--browser=chromium|webkit] [--port=8093] */
import { act, clickAt, cliArgs, counter, launch, opener, read, renderInfo, same, serve, settle } from './harness.mjs';

const args = cliArgs();
const name = args.browser || 'chromium';
const { ok, done } = counter();
const { url, stop } = await serve(args.port || 8093);
const browser = await launch(name);
const ctx = await browser.newContext({ viewport: { width: 1400, height: 820 } });
const { open, errors } = opener(ctx, url);
const rested = async (p) => {
  await p.waitForFunction(() => ATLAS_APP.board() && !ATLAS_APP.board().moving, null, { timeout: 8000 });
  return p.evaluate(() => ({ ...ATLAS_APP.board(), said: document.querySelector('.outcome').textContent, text: document.querySelector('#insp').textContent, live: document.querySelector('#live').textContent }));
};
const see = async (p, o) => { await p.click(`[data-act="observe:${o}"]`); return rested(p); };
const meet = (b) => Math.hypot(...b.outputs[0].map((v, i) => v - b.outputs[1][i])) < 1e-3;
const j = JSON.stringify;

/* Open from E01, from a scaffold pose of our own. */
const page = await open();
await clickAt(page, 'E01');
await page.mouse.move(300, 760);
await page.mouse.down();
await page.mouse.move(360, 740, { steps: 4 });
await page.mouse.up();
await settle(page);
const start = await read(page);
await page.click('[data-act="compare:twist"]');
const first = await rested(page);
const s0 = await read(page);
ok(s0.compare === 'twist' && s0.view === 'worlds' && s0.anchor === 'E01' && s0.sel === 'E01', 'the comparison opens in Worlds with E01 as its anchor', s0);
ok(/not isomorphic/.test(first.said) && !meet(first), 'over ℚ: not isomorphic, and the outputs stand apart', first.said);
ok(!/mathematics established/.test(first.text) && /no claim yet/.test(first.text), 'a bare calculation is not called established');
ok(/y² = x³ − x/.test(first.text) && /y² = x³ − 4x/.test(first.text), 'both equations are written out');

/* Each observation against its worked value. */
const want = {
  'j': [true, /the same value/, /1728/],
  'sqrt2': [true, /: isomorphic/, /u = √2/],
  'trace-3': [true, /the same value/, /4 points, trace 0/],
  'trace-5': [false, /different values/, /8 points, trace −2.*4 points, trace 2/],
};
for (const [id, [together, said, shows]] of Object.entries(want)) {
  const b = await see(page, id);
  ok(meet(b) === together && said.test(b.said) && shows.test(b.text), `${id}: outputs ${together ? 'meet' : 'separate'} and the card agrees`, b.said);
  ok(j(b.sources) === j(first.sources), `${id}: both curves stayed where they were`);
}
ok(/SN02/.test((await see(page, 'sqrt2')).text) && !/SN02/.test((await see(page, 'j')).text), 'SN02 is named only for an isomorphism over a stated field');

/* 3, then 5, then 3 again. */
const a = await see(page, 'trace-3');
const b = await see(page, 'trace-5');
const c = await see(page, 'trace-3');
ok(meet(a) && !meet(b) && j(a.outputs) === j(c.outputs) && a.text === c.text, '3, 5, 3 separates and reunites the outputs exactly');
await see(page, 'trace-5');
const counts = await page.$$eval('table.counts tbody tr', (l) => l.map((r) => [...r.querySelectorAll('td')].slice(1).map((t) => +t.textContent)));
ok(j(counts) === j([[1, 1, 2, 2, 1, 1, 8], [1, 0, 1, 1, 0, 1, 4]]), 'the count at 5 is shown point by point', counts);
ok(/a₅ = 5 \+ 1 − 8 = −2/.test((await read(page)).text), 'the trace is worked out from the count');

/* A missing value is no value: it reaches no column and joins no group. */
const two = await see(page, 'trace-2');
ok(/nothing to compare/.test(two.said) && !meet(two) && two.outputs.every((o) => o[0] < b.outputs[0][0] - 0.2), 'at 2 both stop short of the values and never meet', two.outputs);

/* Pointer on the stage, keyboard, camera. */
const pose = (await read(page)).pose;
await clickAt(page, 'chip:j');
await rested(page);
ok((await read(page)).observe === 'j', 'an observation can be picked on the stage');
await page.focus('#viewWorlds');
await page.keyboard.press(']');
const next = await rested(page);
ok((await read(page)).observe === 'sqrt2' && /isomorphic/.test(next.live), 'the bracket keys step the observation, and it is announced', next.live);
ok(same((await read(page)).pose, pose), 'changing the observation leaves the camera alone');

/* Return, Back and Forward. */
await page.click('[data-act="return"]');
await page.waitForFunction(() => ATLAS_APP.state().compare === null);
await settle(page);
const back = await read(page);
ok(back.view === 'scaffold' && back.sel === 'E01' && same(back.pose, start.pose) && back.text === start.text, 'Return restores the scaffold exactly as it was left', back.view);
await page.goForward();
await page.waitForFunction(() => ATLAS_APP.state().compare === 'twist');
ok((await read(page)).observe === 'sqrt2', 'browser Forward reopens the same observation');
await rested(page);
await page.click('#viewScaffold');
await settle(page);
const left = await read(page);
ok(left.compare === null && left.view === 'scaffold' && left.sel === 'E01', 'choosing another view closes the comparison', left.view);
await page.close();

/* Links. */
const deep = await open('#anchor=E01&compare=twist&observe=trace-5');
ok(/different values/.test((await rested(deep)).said), 'a link opens the comparison at one observation');
await deep.click('#viewWorlds');
ok((await deep.evaluate(() => ATLAS_APP.view())) === 'worlds', 'the Worlds button is harmless while comparing');
await deep.evaluate(() => ATLAS_APP.state().compare || ATLAS_APP.compare('twist'));
await deep.check('#acceptedOnly');
await deep.waitForFunction(() => /nothing to compare/.test(document.querySelector('.outcome')?.textContent ?? ''));
const strict = await rested(deep);
ok(/not accepted yet/.test(strict.text) && !meet(strict), 'accepted-only: blocked results form no common value', strict.said);
await deep.uncheck('#acceptedOnly');
await deep.uncheck('#previewOn');
const plain = await read(deep);
ok(plain.compare === null && !/Two curves/.test(plain.text) && (await deep.evaluate(() => ATLAS_APP.board() === null)), 'preview off closes the comparison and its offer');
await deep.close();
for (const [hash, why] of [['#anchor=E01&compare=nope', /nope/], ['#anchor=E01&compare=twist&observe=trace-7', /trace-7/]]) {
  const bad = await open(hash);
  const r = await read(bad);
  ok(why.test(r.text), 'a bad link says why: ' + hash, r.text.slice(0, 120));
  await bad.close();
}

/* Narrow stage. */
const tall = await open('#anchor=E01&compare=twist&observe=trace-5');
await tall.setViewportSize({ width: 820, height: 1180 });
await rested(tall);
await settle(tall);
const free = await tall.evaluate(() => ({ edge: document.querySelector('#side').getBoundingClientRect().left, x: ['chip:q-iso', 'chip:trace-2'].map((i) => ATLAS_APP.screenPos(i)[0]) }));
ok(free.x.every((v) => v > 0 && v < free.edge - 10), 'portrait: the whole rail stays clear of the inspector', free);

/* Stepping through everything again must not grow the scene. */
const all = ['q-iso', 'j', 'sqrt2', 'trace-3', 'trace-5', 'trace-2'];
const round = async () => { for (const o of all) await see(tall, o); };
await round();
const m0 = await renderInfo(tall);
for (let i = 0; i < 3; i++) await round();
const m1 = await renderInfo(tall);
ok(m1.geometries <= m0.geometries && m1.textures <= m0.textures, 'three more rounds leave no geometry or texture behind', [m0, m1]);
await tall.close();

/* Reduced motion: values are in place at once. */
const calm = await browser.newContext({ viewport: { width: 1400, height: 820 }, reducedMotion: 'reduce' });
const quiet = opener(calm, url);
const still = await quiet.open('#anchor=E01&compare=twist&observe=trace-3');
await rested(still);
const jump = await still.evaluate(() => { document.querySelector('[data-act="observe:trace-5"]').click(); return ATLAS_APP.board(); });
ok(!jump.moving && !meet(jump), 'reduced motion: the values change without travelling', jump);

const all_errors = [...errors, ...quiet.errors];
ok(all_errors.length === 0, 'zero page errors', all_errors.join(' | '));
await browser.close();
stop();
process.exit(done(name + ' twist'));
