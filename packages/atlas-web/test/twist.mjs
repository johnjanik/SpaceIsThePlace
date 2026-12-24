#!/usr/bin/env node
/* The twist comparison (VI05): two fixed curves, one observation at a time,
   on the board in Worlds and as a path in Route.
   Real pointer and keyboard events; hooks only read state.
   Usage: node test/twist.mjs [--browser=chromium|webkit] [--port=8093] */
import { act, clickAt, cliArgs, counter, launch, opener, read, renderInfo, same, serve, settle } from './harness.mjs';

const args = cliArgs();
const name = args.browser || 'chromium';
const { ok, done } = counter();
const { url, stop: quit } = await serve(args.port || 8093);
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
ok(/stated by one claim/.test(first.text) && /claim 0316/.test(first.text) && /0 of 16 cited claims accepted/.test(first.text) && /comparison unreviewed/.test(first.text), 'the card names the claim behind the result and says that nobody accepted it');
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

/* The same comparison as a path in Route. */
const stop = (p) => p.evaluate(() => {
  const q = ATLAS_APP.path();
  return { ...ATLAS_APP.state(), path: q, at: q?.stops.findIndex((s) => s.current), pos: document.querySelector('#routePos').textContent, menu: document.querySelector('#routeSel').value,
    chips: document.querySelectorAll('#insp .chip5').length, asks: [...document.querySelectorAll('#insp .q')].map((e) => e.textContent), text: document.querySelector('#insp').textContent, live: document.querySelector('#live').textContent, pose: ATLAS_APP.pose() };
});
const way = await open();
await way.keyboard.press('3');
for (let i = 0; i < 4; i++) await way.keyboard.press('ArrowRight');
const tour = await stop(way);
ok(tour.path === null && tour.menu === '' && tour.pos === 'Step 5 of 9' && tour.chips === 5, 'the prime route is still the default, with its nine steps', tour.pos);
await way.mouse.move(500, 700);
await way.mouse.wheel(0, 120);
const held = (await stop(way)).pose;
await way.focus('#routeSel');
await way.selectOption('#routeSel', 'twist');
const r1 = await stop(way);
ok(r1.compare === 'twist' && r1.view === 'route' && r1.anchor === 'E01' && r1.at === 0 && r1.pos === 'Step 1 of 6', 'the route menu opens the comparison on E01', r1.pos);
ok(await way.isDisabled('#routePrev') && !(await way.isDisabled('#routeNext')), 'a path has a first step');
const seenAt = [];
for (let i = 0; i < 6; i++) {
  seenAt.push(await stop(way));
  if (i % 2) await way.click('#routeNext', { force: i === 5 });
  else await way.keyboard.press('ArrowRight');
}
ok(j(seenAt.map((s) => s.observe)) === j(['q-iso', 'j', 'sqrt2', 'trace-3', 'trace-5', 'trace-2']), 'Next and the arrow keys walk the six stops in order', seenAt.map((s) => s.observe));
ok(seenAt.every((s) => s.chips === 5 && s.asks.length === 3), 'every stop answers three questions with five chips');
ok((await stop(way)).observe === 'trace-2' && await way.isDisabled('#routeNext'), 'the last step is the end, without wrapping round');
const drawn = seenAt[5].path;
ok(j(drawn.stops.map((s) => s.values.length)) === j([2, 1, 1, 1, 2, 2]), 'values share a card exactly where they agree', drawn.stops.map((s) => s.values.length));
ok(drawn.stops.every((s) => s.reach.every((x) => (s.id === 'trace-2' ? x < 0.5 : x === 1))), 'only the lines at 2 break off before a value', drawn.stops.map((s) => s.reach));
ok(seenAt.every((s) => j(s.path.rails) === j(drawn.rails)) && drawn.stops.every((s) => s.values.every((y) => Math.abs(y) < Math.abs(drawn.rails[0]) - 0.05)), 'the two curves keep their own rails, clear of every value');
ok(/√2/.test(seenAt[2].text) && /into its negative/.test(seenAt[2].text), 'the stop over ℚ(√2) says what leads back to ℚ');
await clickAt(way, 'chip:trace-5');
ok((await stop(way)).observe === 'trace-5', 'a stop can be picked on the stage');
await way.click('[data-act="view:worlds"]');
const onBoard = await rested(way);
ok((await read(way)).view === 'worlds' && /different values/.test(onBoard.said) && !meet(onBoard), 'the board in Worlds opens at the same observation');
await way.click('[data-act="view:route"]');
await way.keyboard.press('[');
const fresh = await stop(way);
ok(fresh.view === 'route' && fresh.observe === 'trace-3' && /Point count at 3: the same value/.test(fresh.live), 'back in Route the bracket keys step the same path', fresh.live);
await way.click('[data-act="return"]');
await way.waitForFunction(() => ATLAS_APP.state().compare === null);
const home = await stop(way);
ok(home.view === 'route' && home.pos === 'Step 5 of 9' && home.text === tour.text && home.anchor === tour.anchor && same(home.pose, held), 'Return leads back to the same step of the prime route, camera included', [home.pos, home.anchor]);
await way.selectOption('#routeSel', 'twist');
await way.selectOption('#routeSel', '');
const plainTour = await stop(way);
ok(plainTour.view === 'route' && plainTour.compare === null && plainTour.pos === 'Step 5 of 9', 'choosing the prime route closes the comparison and stays in Route');
/* The menu can lead from one comparison to another, and Return then has a long name to show. */
await way.selectOption('#routeSel', 'twist');
await way.selectOption('#routeSel', 'langlands');
const label = await way.$eval('.trail [data-act="return"]', (b) => {
  const [r, box] = [b, b.parentElement].map((e) => e.getBoundingClientRect());
  return { text: b.textContent, fits: r.left >= box.left && r.right <= box.right && b.scrollWidth <= b.clientWidth };
});
ok(/Two curves, one shadow/.test(label.text) && label.fits, 'a long name on Return stays inside its box', label);
await way.selectOption('#routeSel', '');
await way.uncheck('#previewOn');
ok(j(await way.$$eval('#routeSel option', (l) => l.map((o) => o.value))) === j(['']), 'with the preview off the menu holds only the prime route');
await way.close();
const far = await open('#view=route&anchor=E01&compare=twist&observe=sqrt2');
ok((await stop(far)).at === 2, 'a link opens the path at one stop');
await far.check('#acceptedOnly');
const none = await stop(far);
ok(none.path.stops.every((s) => s.values.length === 2 && s.reach.every((x) => x < 0.5)), 'accepted-only: every line breaks off and no card is shared');
await far.uncheck('#acceptedOnly');
const lap = async () => { for (const o of ['q-iso', 'j', 'sqrt2', 'trace-3', 'trace-5', 'trace-2']) await far.click(`[data-act="observe:${o}"]`); await settle(far); };
await lap();
const p0 = await renderInfo(far);
for (let i = 0; i < 3; i++) await lap();
const p1 = await renderInfo(far);
ok(p1.geometries <= p0.geometries && p1.textures <= p0.textures, 'walking the path again leaves no geometry or texture behind', [p0, p1]);
await far.setViewportSize({ width: 820, height: 1180 });
await settle(far);
const slim = await far.evaluate(() => ({ edge: document.querySelector('#side').getBoundingClientRect().left, x: ['chip:q-iso', 'chip:trace-2'].map((i) => ATLAS_APP.screenPos(i)[0]) }));
ok(slim.x.every((v) => v > 0 && v < slim.edge - 10), 'portrait: all six stops stay clear of the inspector', slim);
await far.close();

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

/* A tab that an earlier build left open: its remembered place has fewer fields, or names that are gone. */
const remembered = async (nav) => {
  const p = await open();
  await p.evaluate((n) => history.replaceState({ atlas: 1, depth: 0, place: { nav: n, floors: null, poses: {} } }, ''), nav);
  await p.reload();
  await p.waitForFunction(() => window.ATLAS_APP?.ready, null, { timeout: 30000 });
  await settle(p);
  return p;
};
const before = { view: 'scaffold', lane: 'kinddef', anchor: 'E01', focus: 'E01', crossing: null, filter: 'reviewed' };
const kept = await remembered(before);
await kept.keyboard.press('3');
for (let i = 0; i < 8; i++) await kept.keyboard.press('ArrowRight');
const nine = await kept.textContent('#routePos');
await kept.selectOption('#routeSel', 'twist');
const k = { ...(await read(kept)), pos: await kept.textContent('#routePos') };
ok(nine === 'Step 9 of 9' && k.compare === 'twist' && k.pos === 'Step 1 of 6' && /Isomorphism over/.test(k.text), "a tab left open by an earlier build opens the comparison from the prime route's last step", [nine, k.pos, k.text.slice(0, 120)]);
await kept.close();
const lost = await remembered({ ...before, focus: 'E02', crossing: 'renamed' });
const l = await read(lost);
ok(/no crossing renamed/.test(l.text) && l.crossing === null, 'a remembered crossing that is gone is named, not opened', l.text.slice(0, 120));
await lost.close();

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
quit();
process.exit(done(name + ' twist'));
