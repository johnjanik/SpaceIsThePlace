#!/usr/bin/env node
/* E in the Langlands chart (VI06): two routes from the motive to the
   L-function, one factor at a time, and a position that stays empty.
   On the global chart in Worlds and as a second route in Route.
   Real pointer and keyboard events; hooks only read state.
   Usage: node test/circuit.mjs [--browser=chromium|webkit] [--port=8095] */
import { act, clickAt, cliArgs, counter, launch, opener, renderInfo, same, serve, settle } from './harness.mjs';

const args = cliArgs();
const { ok, done } = counter();
const { url, stop: quit } = await serve(args.port || 8095);
const browser = await launch(args.browser || 'chromium');
const ctx = await browser.newContext({ viewport: { width: 1400, height: 820 } });
const { open, errors } = opener(ctx, url);
const j = JSON.stringify;
const STOPS = ['motive', 'etale', 'modularity', 'explicit', 'hasseweil', 'factor-3', 'factor-5', 'theorem', 'empty'];
const now = async (p) => {
  await p.waitForFunction(() => !ATLAS_APP.circuit()?.moving, null, { timeout: 8000 });
  return p.evaluate(() => ({
    ...ATLAS_APP.state(), drawn: ATLAS_APP.circuit(), worlds: ATLAS_APP.worlds(), pose: ATLAS_APP.pose(),
    text: document.querySelector('#insp').textContent, live: document.querySelector('#live').textContent, said: document.querySelector('#insp .outcome')?.textContent ?? '',
    chips: document.querySelectorAll('#insp .chip5').length, asks: [...document.querySelectorAll('#insp .q')].map((e) => e.textContent),
    pos: document.querySelector('#routePos').textContent, menu: document.querySelector('#routeSel').value,
    picker: document.querySelector('#secWorlds').style.display !== 'none', back: document.querySelector('[data-act="return"]')?.textContent ?? '',
  }));
};
const see = async (p, stop) => { await p.click(`[data-act="observe:${stop}"]`); return now(p); };
const lit = (s) => s.drawn.links.filter((l) => l.lit).map((l) => l.over).join();
const closed = (p) => p.waitForFunction(() => ATLAS_APP.state().compare === null);

/* Three independent readers, side by side. */
async function onChart() {
/* In place on the chart. The reader had another chart open before. */
const page = await open();
await page.evaluate(() => ATLAS_APP.setChart('local'));
const mine = (await now(page)).worlds;
await clickAt(page, 'E01');
await page.mouse.move(300, 760);
await page.mouse.down();
await page.mouse.move(360, 740, { steps: 4 });
await page.mouse.up();
await settle(page);
const start = await now(page);
await page.click('[data-act^="compare:langlands"]');
const first = await now(page);
ok(first.view === 'worlds' && first.anchor === 'E01' && first.observe === 'motive', 'the circuit opens in Worlds with E01 as its anchor', [first.view, first.anchor, first.observe]);
ok(first.worlds.chart === 'global' && first.worlds.ident === 'h1e' && !first.picker, 'it holds the global chart and the identity of h¹(E)', first.worlds);
ok(first.drawn.links.length === 4 && first.drawn.links.every((l) => l.reach === 1), 'four supported links reach their ends', first.drawn.links);
ok(first.drawn.badges === 3 && first.drawn.empty === 'empty: no comparison for E', 'three intake badges and one empty position', [first.drawn.badges, first.drawn.empty]);
ok(j(first.drawn.links.filter((l) => l.dashed).map((l) => l.over)) === j(['hasseweil']), 'the direct route has its own line pattern');
ok(/0 of \d+ cited claims accepted/.test(first.text), 'the card says that nobody accepted the claims yet');
ok(/circuit unreviewed/.test(first.text) && /E01 enters as h¹\(E\)/.test(first.said), 'the binding is stated and marked as a preview', first.said);

const want = {
  etale: ['etale', /h¹\(E\) → E06/, /claim 0078/, /Claim 0115 stands on the same arrow\. It is about M04 and does not count here/],
  modularity: ['modularity', /E06 → f_E/, /claim 0079/, /Claim 0116/],
  explicit: ['explicit', /f_E → L\(E,s\)/, /claim 0080/, /Claim 0117/],
  hasseweil: ['hasseweil', /h¹\(E\) → L\(E,s\)/, /claim 0081/, /Claim 0118/],
};
for (const [stop, [over, said, claim, other]] of Object.entries(want)) {
  const s = await see(page, stop);
  ok(lit(s) === over && said.test(s.said) && claim.test(s.text) && other.test(s.text) && s.drawn.tokens.length === 1, `${stop}: one link is lit, with E's own claim, and M04's is set aside`, [lit(s), s.said]);
}

const form = await see(page, 'modularity');
ok(/η\(4z\)²η\(8z\)²q − 2q⁵ − 3q⁹/.test(form.text) && /η\(8z\)⁸\/\(η\(4z\)²η\(16z\)²\)q \+ 2q⁵/.test(form.text) && /the conductor alone picks it out/.test(form.text), 'the newforms of both worked curves are shown with their levels');
ok(/Claim 0328 continues L\(E,s\) to the whole plane/.test((await see(page, 'explicit')).text), 'the continuation has its own claim');

/* One factor, both conventions, then the theorem. */
const three = await see(page, 'factor-3');
ok(/the same factor/.test(three.said) && j(three.drawn.notes.slice(1)) === j(['E at 3: 1 + 3T²', 'E′ at 3: 1 + 3T²', 'counted 0, 0 · newforms 0, 0']), 'at 3 both curves have the factor 1 + 3T²', three.drawn.notes);
const five = await see(page, 'factor-5');
ok(/different factors/.test(five.said) && j(five.drawn.notes.slice(1)) === j(['E at 5: 1 + 2T + 5T²', 'E′ at 5: 1 − 2T + 5T²', 'counted −2, 2 · newforms −2, 2']), 'at 5 the factors differ in one sign', five.drawn.notes);
ok(/Geometric Frobenius on E06, read with ℓ = 3/.test(five.text) && /Arithmetic Frobenius on E06 would give 1 \+ 2T\/5 \+ T²\/5/.test(five.text), 'the Frobenius convention is stated, and what the other one would give');
ok(/has the reciprocal of this polynomial as its factor at 5/.test(five.text), 'the factor is the reciprocal of the polynomial shown');
ok(/a₅ = −28 pointsclaim 0321a₅ = −2level 32claim 0331/.test(five.text) && /a₅ = 24 pointsclaim 0323a₅ = 2level 64claim 0332/.test(five.text), 'the count and the newform stand side by side, each with its own claim');
ok(/Neither calculation uses the other/.test(five.text) && /every good prime p ≠ ℓ is claim 0079/.test(five.text) && /A finite calculation/.test(five.text), 'the finite calculation is told apart from the theorem');
ok(/count −2, newform −2, polynomial 1 \+ 2T \+ 5T²/.test(five.live), 'and both numbers are announced', five.live.slice(0, 120));
ok(five.drawn.tokens.length === 2 && Math.hypot(...five.drawn.tokens[0].map((v, i) => v - five.drawn.tokens[1][i])) < 1e-3, 'both routes end at one point', five.drawn.tokens);
const all = await see(page, 'theorem');
ok(lit(all) === 'etale,modularity,explicit,hasseweil' && /Agreement at 3 and 5 does not prove it/.test(all.text) && /conductors 32 and 64 do \(claims 0329 and 0330\)/.test(all.text) && /whole plane over to L\(E,s\) \(claim 0328\)/.test(all.text), 'the theorem uses all four links and says what two factors cannot do');
ok(all.chips === 5 && /converse theorem/i.test(all.text) && !/converse/.test(j(all.drawn)), 'the converse is named as a condition and never drawn');

/* The empty position, by pointer, on the stage. */
await clickAt(page, 'chip:empty');
const none = await now(page);
ok(none.observe === 'empty' && /nothing is compared/.test(none.said), 'the empty position can be picked', none.observe);
ok(/13 claims, all about M04/.test(none.text) && /a proposal, blocked/.test(none.text) && lit(none) === '' && none.drawn.tokens.length === 0, 'it explains what is missing and borrows nothing from M04');
ok(j(none.asks) === j(['What would fill it?']) && none.chips === 5, 'it asks one question: what would fill it', none.asks);
await clickAt(page, 'chip:etale');
ok((await now(page)).observe === 'etale', 'a position on the chart leads to its step');

/* Keyboard, camera, narration. */
const pose = (await now(page)).pose;
await page.focus('#viewWorlds');
await page.keyboard.press('[');
const kb = await now(page);
ok(kb.observe === 'motive' && /The curve enters as a motive/.test(kb.live) && same(kb.pose, pose), 'the bracket keys step the circuit, it is announced, the camera stays', kb.live.slice(0, 80));

/* To the twist count and back. */
await see(page, 'factor-5');
await act(page, 'compare:twist:trace-5');
const count = await now(page);
ok(count.compare === 'twist' && count.observe === 'trace-5' && /Return to E in the Langlands chart/.test(count.back), 'the factor leads to the count it came from', [count.compare, count.back]);
await page.click('[data-act="compare:langlands:factor-5"]');
const again = await now(page);
ok(again.compare === 'langlands' && again.observe === 'factor-5' && /Return to .*curves/i.test(again.back), 'and the count leads into the chart', again.back);
await page.click('[data-act="return"]');
await page.waitForFunction(() => ATLAS_APP.state().compare === 'twist');
await page.click('[data-act="return"]');
await page.waitForFunction(() => ATLAS_APP.state().compare === 'langlands');
await page.click('[data-act="return"]');
await closed(page);
await settle(page);
const back = await now(page);
ok(back.view === 'scaffold' && back.sel === 'E01' && same(back.pose, start.pose) && back.text === start.text, 'three returns lead back to the curve, exactly as it was left', back.view);
await page.click('#viewWorlds');
const chart = await now(page);
ok(chart.worlds.chart === mine.chart && chart.worlds.ident === mine.ident && chart.picker, 'the reader has their own chart back', chart.worlds);
await page.close();

}
async function waysIn() {
/* From a realization, with its crossing open. */
const real = await open();
await clickAt(real, 'E01');
await act(real, 'follow:ladic');
const e06 = await now(real);
await real.click('[data-act="compare:langlands:etale"]');
const from = await now(real);
ok(from.observe === 'etale' && from.anchor === 'E01' && from.focus === 'E06' && /Return to E06/.test(from.back), 'E06 opens the step that reaches it', [from.observe, from.focus, from.back]);
await real.reload();
await real.waitForFunction(() => window.ATLAS_APP?.ready && ATLAS_APP.circuit());
ok(j([(await now(real)).observe, (await now(real)).back]) === j([from.observe, from.back]), 'a reload keeps the step and the way back');
await real.click('[data-act="return"]');
await closed(real);
await settle(real);
const e06b = await now(real);
ok(e06b.sel === 'E06' && e06b.crossing === 'ladic' && /Return to E01/.test(e06b.back) && e06b.back === e06.back, 'Return leads to the earlier realization, crossing still open', [e06b.sel, e06b.crossing, e06b.back]);
await real.click('[data-act="compare:langlands:etale"]');
await now(real);
await act(real, 'view:scaffold');
const home = await now(real);
ok(home.view === 'scaffold' && home.sel === 'E01' && home.compare === null, 'the other way out leads to E01 on the scaffold', [home.view, home.sel]);
await real.close();

/* Outside the circuit the chart itself explains the empty position and offers the way in. */
const plain = await open('#view=worlds&anchor=E01&compare=langlands&observe=motive');
await now(plain);
const spots = await plain.evaluate(() => ['chip:empty', 'chip:motive'].map((i) => ATLAS_APP.screenPos(i)));
await plain.evaluate(() => { ATLAS_APP.setChart('global'); });
await plain.click('[data-act="return"]');
await closed(plain);
await plain.click('#viewWorlds');
await plain.evaluate(() => ATLAS_APP.setChart('global'));
await plain.check('input[name=ident][value=h1e]');
await plain.mouse.click(...spots[0]);
const gap = await now(plain);
ok(/empty position/.test(gap.text) && /no evidence about this one/.test(gap.text), 'the empty position answers on the plain chart too', gap.text.slice(0, 120));
const early = await plain.evaluate(([x, y]) => {
  for (const v of ['m04', 'h1e']) document.querySelector(`input[name=ident][value=${v}]`).click();
  document.querySelector('#insp').textContent = '';
  for (const type of ['pointerdown', 'pointerup']) document.elementFromPoint(x, y).dispatchEvent(new PointerEvent(type, { bubbles: true, clientX: x, clientY: y }));
  return document.querySelector('#insp').textContent;
}, spots[0]);
ok(/empty position/.test(early), 'a click counts even before the changed chart has drawn its first frame', early.slice(0, 120));
await plain.click('[data-act="compare:langlands:empty"]');
ok((await now(plain)).observe === 'empty', 'and leads into the circuit at that step');
await plain.click('[data-act="return"]');
await closed(plain);
ok((await now(plain)).worlds.ident === 'h1e', 'the chosen identity is still there');
await plain.mouse.click(...spots[1]);
ok(/manifestation in Motivic world/.test((await now(plain)).text) && await plain.isVisible('[data-act="compare:langlands:motive"]'), 'h¹(E) on the chart offers the same circuit');
await plain.check('input[name=ident][value=m04]');
await plain.mouse.click(...spots[1]);
ok(!(await plain.isVisible('[data-act^="compare:langlands"]')), 'M04 in the same position offers nothing about E');
await plain.close();

}
async function asRoute() {
/* The second route. */
const way = await open();
await way.keyboard.press('3');
for (let i = 0; i < 4; i++) await way.keyboard.press('ArrowRight');
const prime = await now(way);
ok(prime.menu === '' && prime.pos === 'Step 5 of 9' && prime.compare === null, 'the prime route is still the default', prime.pos);
ok(j(await way.$$eval('#routeSel option', (l) => l.map((o) => o.value))) === j(['', 'classifier', 'twist', 'langlands']), 'the menu holds the prime route, the square, the twist and the circuit');
await way.focus('#routeSel');
await way.selectOption('#routeSel', 'langlands');
const walked = [];
for (let i = 0; i < 9; i++) {
  walked.push(await now(way));
  if (i % 2) await way.click('#routeNext', { force: i === 8 });
  else if (i < 8) await way.keyboard.press('ArrowRight');
}
ok(j(walked.map((s) => s.observe)) === j(STOPS) && walked[8].pos === 'Step 9 of 9', 'Next and the arrow keys walk the nine steps in order', walked.map((s) => s.observe));
ok(walked.every((s) => s.chips === 5) && walked.slice(0, 8).every((s) => s.asks.length === 3), 'every step has five chips and its own reverse conditions');
ok(new Set(walked.slice(0, 8).map((s) => s.text.match(/let me go back\?(.*?)Structure/)?.[1])).size >= 7, 'the reverse conditions belong to the step');
ok(await way.isDisabled('#routeNext'), 'the last step is the end');
const reversed = [];
for (let i = 0; i < 9; i++) { reversed.push(await now(way)); await way.keyboard.press('ArrowLeft'); }
ok(j(reversed.map((s) => [s.observe, s.text, s.drawn.links])) === j([...walked].reverse().map((s) => [s.observe, s.text, s.drawn.links])), 'walked backwards, every step says and draws the same');
ok(reversed.every((s) => s.drawn.links.length === 4) && !/converse/.test(j(reversed.map((s) => s.drawn))), 'walking back adds no link and no converse theorem');
await clickAt(way, 'chip:theorem');
ok((await now(way)).observe === 'theorem', 'a card can be picked on the stage');
await act(way, 'view:worlds');
ok((await now(way)).view === 'worlds' && (await now(way)).observe === 'theorem', 'the chart opens at the same step');
await act(way, 'view:route');
await way.click('[data-act="return"]');
await closed(way);
const resumed = await now(way);
ok(resumed.view === 'route' && resumed.pos === 'Step 5 of 9' && resumed.text === prime.text, 'Return leads back to the same step of the prime route', resumed.pos);
await way.uncheck('#previewOn');
ok(j(await way.$$eval('#routeSel option', (l) => l.map((o) => o.value))) === j(['']), 'with the preview off only the prime route is left');
await way.close();

}
async function limits() {
/* Accepted-only, leaks, portrait, bad links. */
const far = await open('#view=route&anchor=E01&compare=langlands&observe=theorem');
await far.check('#acceptedOnly');
const strict = await now(far);
ok(strict.drawn.links.every((l) => l.reach < 0.5 && !l.lit) && /not accepted yet/.test(strict.text) && strict.drawn.notes.includes('the routes do not meet'), 'accepted-only: all four links break off', strict.drawn.links);
await see(far, 'factor-5');
ok(!/1 \+ 2T/.test(j((await now(far)).drawn.notes)), 'accepted-only: no factor is shown either', (await now(far)).drawn.notes);
await far.uncheck('#acceptedOnly');
ok((await now(far)).drawn.links.every((l) => l.reach === 1), 'and the links return');
const lap = async () => { for (const v of ['worlds', 'route']) { await far.click('#view' + v[0].toUpperCase() + v.slice(1)); for (const o of STOPS) await far.click(`[data-act="observe:${o}"]`); } await settle(far); };
await lap();
const p0 = await renderInfo(far);
for (let i = 0; i < 3; i++) await lap();
const p1 = await renderInfo(far);
ok(p1.geometries <= p0.geometries && p1.textures <= p0.textures, 'repeated walks leave no geometry or texture behind', [p0, p1]);
await far.setViewportSize({ width: 820, height: 1180 });
await settle(far);
const slim = await far.evaluate(() => ({ edge: document.querySelector('#side').getBoundingClientRect().left, x: ['chip:motive', 'chip:theorem', 'chip:empty'].map((i) => ATLAS_APP.screenPos(i)[0]) }));
ok(slim.x.every((v) => v > 0 && v < slim.edge - 10), 'portrait: both ends stay clear of the inspector', slim);
await far.close();
for (const [hash, why] of [['#anchor=E01&compare=langlands&observe=flow', /flow/], ['#anchor=M04&compare=langlands', /starts at E01/]]) {
  const bad = await open(hash);
  ok(why.test((await now(bad)).text), 'a bad link says why: ' + hash, (await now(bad)).text.slice(0, 120));
  await bad.close();
}
const calm = await browser.newContext({ viewport: { width: 1400, height: 820 }, reducedMotion: 'reduce' });
const still = await opener(calm, url).open('#anchor=E01&compare=langlands&observe=motive');
const jump = await still.evaluate(() => { document.querySelector('[data-act="observe:etale"]').click(); return ATLAS_APP.circuit().moving; });
ok(jump === false, 'reduced motion: the token is at its end at once');
await calm.close();
}
await Promise.all([onChart(), waysIn().then(asRoute), limits()]);

ok(errors.length === 0, 'no page errors', errors);
await browser.close();
quit();
process.exit(done('circuit'));
