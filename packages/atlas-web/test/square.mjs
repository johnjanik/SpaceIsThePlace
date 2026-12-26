#!/usr/bin/env node
/* What a point of the classifier means (VI02): the line from E04 to E01 opens
   into the square that gives a curve back from its classifying map, five steps
   that need each other, and five changes that break one of them.
   Real pointer and keyboard events; hooks only read state.
   Usage: node test/square.mjs [--browser=chromium|webkit] [--port=8101] */
import { act, clickAt, cliArgs, counter, launch, opener, renderInfo, same, serve, settle } from './harness.mjs';

const args = cliArgs();
const { ok, done } = counter();
const { url, stop: quit } = await serve(args.port || 8101);
const browser = await launch(args.browser || 'chromium');
const ctx = await browser.newContext({ viewport: { width: 1400, height: 820 } });
const { open, errors } = opener(ctx, url);
const j = JSON.stringify;
const STEPS = ['universal', 'classify', 'restrict', 'identify', 'square'];
const BREAKS = ['reversed', 'other-origin', 'same-j', 'no-comparison', 'doubling'];
const STOPS = ['tether', ...STEPS, 'origin', 'coarse', 'example', 'extend', ...BREAKS];
const now = async (p) => {
  await p.waitForFunction(() => !(ATLAS_APP.square() ?? ATLAS_APP.graph())?.moving, null, { timeout: 8000 });
  return p.evaluate(() => ({
    ...ATLAS_APP.state(), drawn: ATLAS_APP.square(), graph: ATLAS_APP.graph(), pose: ATLAS_APP.pose(),
    text: document.querySelector('#insp').textContent, live: document.querySelector('#live').textContent, said: document.querySelector('#insp .outcome')?.textContent ?? '',
    chips: document.querySelectorAll('#insp .chip5').length, asks: document.querySelectorAll('#insp .q').length,
    steps: [...document.querySelectorAll('#insp ol.nest > li')].map((e) => ({ now: e.getAttribute('aria-current') === 'step', state: e.querySelector('.st').textContent, text: e.textContent })),
    back: document.querySelector('[data-act="return"]')?.textContent ?? '',
  }));
};
const see = async (p, stop) => { await p.click(`[data-act="observe:${stop}"]`); return now(p); };
const closed = (p) => p.waitForFunction(() => ATLAS_APP.state().compare === null);
const states = (s) => s.steps.map((x) => x.state).join();
/** The arrows of one look and color, as one word. */
const drawn = (s, look, color) => s.drawn.arrows.filter((a) => a.look === look && (!color || a.color === color)).map((a) => a.id).join();
const FIVE = (n) => Array.from({ length: 5 }, (_, i) => (i < n ? 'holds' : 'still ahead')).join();

/** E04 is selected, the camera has been turned a little, and the line on the scaffold is the way in. */
const enter = async () => {
  const page = await open();
  await clickAt(page, 'E04');
  await page.mouse.move(300, 760);
  await page.mouse.down();
  await page.mouse.move(360, 740, { steps: 4 });
  await page.mouse.up();
  await settle(page);
  const start = await now(page);
  await clickAt(page, 'arc:classif');
  return { page, start, line: await now(page) };
};

/* Independent readers, side by side. */
async function theSquare() {
const { page, line } = await enter();
ok(line.view === 'scaffold' && line.anchor === 'E04' && line.observe === 'tether' && /Return to E04/.test(line.back), 'the line from E04 to E01 opens into the square', [line.view, line.anchor, line.observe]);
ok(j(await page.$$eval('#insp .obs [data-act]', (l) => l.map((b) => b.dataset.act.split(':')[1]))) === j(STOPS), 'fifteen steps stand in order');
ok(line.drawn.tether && line.drawn.nodes.P === 'ahead' && line.drawn.nodes.U === 'ahead' && drawn(line, 'pale') === 'classify' && drawn(line, 'whole') === 'over', 'at first there is the line, and of the square only the map it stands for', [line.drawn.nodes, line.drawn.arrows]);
ok(line.said === 'a line for the reader, no map' && line.drawn.notes.includes('a line for the reader, no map') && /the same as one such map/.test(line.text), 'and it says that the line is no map', line.said);
ok(/preview · signatures unreviewed/.test(line.text) && /0 of \d+ cited claims accepted/.test(line.text) && states(line) === FIVE(0), 'the card says that nobody has reviewed it, and that all five steps are ahead', states(line));
ok(await page.$eval('#secLegend', (e) => e.style.display) === 'none', 'the legend of the scaffold is put away');

/* Five steps. Each needs what the ones before it have built. */
const built = {
  universal: ['U', 'needs E04, curves with an origin · gives U', 'over,universal'],
  classify: ['E04', 'needs Spec ℚ, E04, E · gives fE', 'over,universal,classify'],
  restrict: ['P', 'needs fE, U · gives P', 'over,universal,classify,restrict,second'],
  identify: ['P', 'needs E, P, the rule that isomorphisms keep the origin · gives α', 'over,universal,classify,restrict,second,identify'],
  square: ['P', 'needs fE, U, E, P, α · gives the square', 'over,universal,classify,restrict,second,identify,square'],
};
for (const [i, stop] of STEPS.entries()) {
  const s = await see(page, stop);
  const [corner, flow, arrows] = built[stop];
  ok(s.drawn.nodes[corner] === 'ok' && s.drawn.nodes.P === (i < 2 ? 'ahead' : 'ok') && drawn(s, 'whole') === arrows && !s.drawn.tether, `${stop}: its arrows are added, and what comes later is still empty`, [s.drawn.nodes, drawn(s, 'whole')]);
  ok(states(s) === FIVE(i + 1) && s.steps[i].now && s.steps.filter((x) => x.now).length === 1 && s.said === flow && s.steps[i].text.includes(flow), `${stop}: the card names what goes in and what comes out`, [states(s), s.said]);
  ok(s.asks === 3 && s.chips === 5 && !s.text.includes('f_E'), `${stop}: three answers and five principles, and f has a lowered letter everywhere`, [s.asks, s.chips]);
}
const whole = await now(page);
await page.focus('#insp details[data-key="arrows"] summary');
await page.keyboard.press(']');
ok(await page.evaluate(() => document.activeElement.closest('details')?.dataset.key) === 'arrows', 'the next step keeps a keyboard reader at The picture in words');
await see(page, 'square');
ok(drawn(whole, 'whole', 'blue') === 'over,classify' && drawn(whole, 'whole', 'teal') === 'universal,square' && j(whole.drawn.ends) === j(['E']), 'two ways lead from E to E04, and both end at the point E', [drawn(whole, 'whole', 'blue'), drawn(whole, 'whole', 'teal'), whole.drawn.ends]);
ok(whole.drawn.cell === 'cartesian' && whole.drawn.notes.includes('cartesian'), 'the square is cartesian');
const sentences = () => page.$$eval('#insp details[data-key="arrows"] li b', (l) => l.map((e) => e.textContent));
ok(/The square in words/.test(whole.text) && (await sentences()).length === whole.drawn.arrows.length && whole.drawn.arrows.length === 7, 'every arrow of the picture is also a sentence, and no other', await sentences());
ok(/A right angle at P and at E marks a pullback\.The double arrow joins the two ways from E to E04\. They agree\./.test(whole.text) && whole.drawn.notes.some((n) => /right angle: a pullback · double arrow: the two ways agree/.test(n)), 'the two signs in the square are explained in the card and below the picture', whole.drawn.notes);

/* The origin, one mark in three places. */
await clickAt(page, 'dot:e');
const mark = await now(page);
ok(mark.observe === 'origin' && j(mark.drawn.marks) === j([['E01', 'O'], ['P', 'f*e'], ['U', 'e']].map(([on, label]) => ({ on, label, lit: true }))) && mark.said === 'O ↦ f*e ↦ e over E', 'one mark on the stage lights all three', [mark.observe, mark.drawn.marks]);
/* The family, the classifier and the line of numbers. */
await clickAt(page, 'dot:E04');
const three = await now(page);
ok(three.observe === 'coarse' && three.said === 'E and E′: two points of E04 over ℚ, one number' && ['curves with an origin and a point', 'curves with an origin', 'j-line: one number j, shared by all twists of a curve', '1728', '0', '−6912/23'].every((n) => three.drawn.notes.includes(n)), 'family, classifier and j-line are three things, and two curves share one number', [three.observe, three.drawn.notes]);

/* The example, drawn and written from the calculation. */
const eg = await see(page, 'example');
ok(eg.drawn.equation === 'y² = x³ − 16x' && j(eg.drawn.chart) === j(['(−1, 0)', '(−16, 0)']) && j(eg.drawn.ladder) === j([['O', 'O'], ['(0, 0)', '(0, 0)'], ['(1, 0)', '(4, 0)'], ['(−1, 0)', '(−4, 0)']]), 'in numbers: the point of the chart, its equation, and where four points go', [eg.drawn.equation, eg.drawn.chart, eg.drawn.ladder]);
ok(['(x, y) ↦ (4x, 8y)', '(x, y) ↦ (x/4, y/8)', '262144'].every((n) => eg.text.includes(n)) && /naturality and descent/.test(eg.text), 'the card gives the inverse, and says what one chart does not show');
const wide = await see(page, 'extend');
ok(wide.said === 'both orders give (−16, 0)' && ['Spec ℚ(√2)', '√2'].every((n) => wide.drawn.notes.includes(n)) && (await sentences())[0] === 'E → Spec ℚ(√2)' && /scale, then extend\(−16, 0\)extend, then scale\(−16, 0\)/.test(wide.text), 'over a larger field both orders give the same point', wide.said);
ok(!/formally|proof assistant|verified|proved/i.test(whole.text + eg.text + wide.text), 'nothing claims a formal proof');
await page.close();
}

async function thePlaces() {
/* Every place on the stage leads to its step. */
const { page, start } = await enter();
await see(page, 'square');
const places = [];
for (const [place, stop] of [['U', 'universal'], ['SpecQ', 'classify'], ['f', 'classify'], ['P', 'restrict'], ['alpha', 'identify'], ['cell', 'square'], ['O', 'origin'], ['f*e', 'origin'], ['E01', 'tether']]) {
  await see(page, 'square');
  await clickAt(page, 'dot:' + place);
  if ((await now(page)).observe !== stop) places.push([place, (await now(page)).observe]);
}
ok(places.length === 0, 'the corners, the arrows and the marks lead to their steps', places);
await clickAt(page, 'chip:same-j');
ok((await now(page)).observe === 'same-j', 'and so do the chips below the picture');

/* Keyboard, narration, camera. */
await see(page, 'classify');
const pose = (await now(page)).pose;
await page.focus('#viewScaffold');
await page.keyboard.press(']');
const kb = await now(page);
ok(kb.observe === 'restrict' && /Pull the family back/.test(kb.live) && /This step needs f E and U\. It gives P\./.test(kb.live) && !kb.live.includes('_') && same(kb.pose, pose), 'the bracket keys step, the step is announced, the camera stays', kb.live.slice(0, 120));

/* Return. The line is there again, exactly as it was left. */
await page.dblclick('[data-act="return"]');
await closed(page);
await settle(page);
const back = await now(page);
ok(back.view === 'scaffold' && back.sel === 'E04' && same(back.pose, start.pose) && back.text === start.text && back.drawn === null, 'Return leads to the scaffold and its line, exactly as they were left', [back.view, back.sel]);
await clickAt(page, 'arc:classif');
ok((await now(page)).observe === 'tether', 'and the line opens again');
await page.close();
}

async function theBreaks() {
/* Changing the origin, deleting the comparison or reversing the arrow breaks its own step, and nothing else is hidden. */
const page = await open('#anchor=E04&compare=classifier&observe=square');
const W = 'waits', H = 'holds', F = 'fails';
const cases = {
  reversed: { at: 1, states: [H, F, W, W, W], why: /has to start at Spec ℚ and end at E04/, look: ['classify', 'whole'] },
  'other-origin': { at: 3, states: [H, H, H, F, W], why: /α sends \(0, 0\) to \(0, 0\), and the marked point of P is the point at infinity/ },
  'same-j': { at: 2, states: [H, H, F, W, W], why: /u⁴ = 4 has no rational solution, so \(−4, 0\) does not lie over f_?E/, look: ['restrict,second', 'cut'] },
  'no-comparison': { at: 4, states: [H, H, H, 'left out', F], why: /α is missing/, look: ['square', 'cut'] },
  doubling: { at: 3, states: [H, H, H, F, W], why: /x ↦ 2x sends 4 rational points to O, so it has no inverse/ },
};
const seen = {};
for (const stop of BREAKS) {
  const s = (seen[stop] = await see(page, stop));
  const want = cases[stop];
  ok(states(s) === want.states.join() && s.steps[want.at].now && /^The step “.+” fails: /.test(s.said) && want.why.test(s.said) && s.drawn.notes.some((n) => want.why.test(n)), `${stop}: one step fails, for its own reason`, [states(s), s.said]);
  ok(s.drawn.cell !== 'cartesian' && !s.drawn.notes.includes('cartesian') && (!want.look || (drawn(s, want.look[1], 'red') === want.look[0])), `${stop}: no square closes, and the break is drawn`, [s.drawn.cell, s.drawn.arrows]);
}
const { reversed, 'other-origin': moved, 'same-j': equal, 'no-comparison': none, doubling } = seen;
const f = reversed.drawn.arrows.find((a) => a.id === 'classify');
ok(f.from[0] > f.to[0] && reversed.drawn.nodes.P === 'waiting' && drawn(reversed, 'waiting') === 'restrict,second,identify,square' && reversed.drawn.notes.includes('needs f_E') && reversed.drawn.ends.length === 0 && /E04 → Spec ℚ f_?E\s*The one map from E04 to Spec ℚ/.test(reversed.text), 'reversed: the arrow points the other way and to no curve, P is empty, and four arrows wait', [f, drawn(reversed, 'waiting'), reversed.drawn.ends]);
ok(moved.drawn.ladder.length === 4 && j(moved.drawn.marks.map((m) => m.on)) === j(['E01', 'P', 'U']) && moved.drawn.marks[0].label === '(0, 0)' && moved.drawn.notes.includes('O') && /on E\(0, 0\)on Pf\*e, the point at infinity/.test(moved.text), 'other origin: the mark of E no longer goes to the mark of P, and O is still a point', moved.drawn.marks);
ok(equal.drawn.equation === 'y² = x³ − 4x' && j(equal.drawn.ends) === j(['E', 'Et']) && equal.drawn.cell === 'none' && /1728/.test(equal.text) && equal.drawn.nodes.P === 'broken' && equal.drawn.notes.includes('no lift of f_E') && /An isomorphism from E to E′ that keeps the originsover ℚneeds u⁴ = 4, so there is none/.test(equal.text), 'equal j: the point leads to another curve, and P stays empty', [equal.drawn.equation, equal.drawn.ends, equal.drawn.nodes]);
ok(none.drawn.notes.includes('?') && !none.drawn.notes.includes('x ↦ (E, x)') && drawn(none, 'none') === 'identify' && /the other\(x, y\) ↦ \(4x, −8y\)/.test(none.text), 'no comparison: a question mark in its place, and two candidates in the card', [none.drawn.notes, drawn(none, 'none')]);
ok(doubling.drawn.cell === 'commutes' && doubling.drawn.notes.includes('commutes') && doubling.drawn.ladder.every(([, to]) => to === 'O') && drawn(doubling, 'whole', 'teal') === 'universal,square' && doubling.drawn.notes.includes('x ↦ (E, 2x)'), 'only commutes: the two ways agree, and four points fall on one', [doubling.drawn.cell, doubling.drawn.ladder]);
ok(states(await see(page, 'square')) === FIVE(5), 'and without a change all five steps hold again');
await page.close();
}

async function theRoute() {
/* The same five steps as a graph of inputs. */
const page = await open('#view=route&anchor=E04&compare=classifier&observe=square');
const s = await now(page);
ok(s.view === 'route' && s.drawn === null && j(s.graph.stations.map((x) => x.id)) === j(STEPS) && s.graph.wires.length === 15 && s.graph.wires.every((w) => w.reach === 1), 'in the Route view the five steps are stations, and fifteen inputs arrive', s.graph.wires.filter((w) => w.reach < 1));
ok(j(s.graph.wires.filter((w) => w.to === 'square').map((w) => w.term)) === j(['f', 'U/M', 'E01', 'P/S', 'alpha']) && s.graph.tokens === 5 && s.graph.stations.filter((x) => x.lit).map((x) => x.id).join() === 'square', 'the square needs five things', s.graph.tokens);
ok(await page.$eval('#routeSel', (e) => e.selectedOptions[0].textContent.startsWith('What does a point of the classifier mean?')) && /Step 6 of 15/.test(await page.$eval('#routePos', (e) => e.textContent)), 'the menu of routes names it');
await page.click('#routeNext');
ok((await now(page)).observe === 'origin' && /The route stays as it is/.test((await now(page)).graph.notes.join()) === false, 'Next goes on to the closer look');
const cut = async (stop) => { const g = (await see(page, stop)).graph; return [g.wires.filter((w) => w.reach < 1).map((w) => w.term + ' ' + w.to).join(), g.stations.map((x) => x.state).join()]; };
ok(j(await cut('reversed')) === j(['f restrict,f square', 'ok,broken,waiting,waiting,waiting']), 'a reversed arrow reaches neither the pullback nor the square', await cut('reversed'));
ok(j(await cut('no-comparison')) === j(['alpha square', 'ok,ok,ok,omitted,broken']), 'without a comparison one input of the square is missing', await cut('no-comparison'));
await see(page, 'example');
ok(j((await now(page)).graph.stations.map((x) => x.text)) === j(['gives U', 'y² = x³ − x', 'y² = x³ − 16x', '(x, y) ↦ (4x, 8y)', 'gives the square']), 'and each station can show its number', (await now(page)).graph.stations.map((x) => x.text));
ok((await see(page, 'extend')).graph.notes.includes('Spec ℚ(√2)') && j(await cut('same-j')) === j(['P/S identify,P/S square', 'ok,ok,broken,waiting,waiting']), 'the base takes its new name here too, and a wrong lift gives no pullback', await cut('same-j'));
await see(page, 'example');
await page.click('[data-act="view:scaffold"]');
await page.waitForFunction(() => ATLAS_APP.square());
ok((await now(page)).observe === 'example' && (await now(page)).drawn.picture === 'chart', 'from the route to the square and the same step');
await page.click('[data-act="view:route"]');
await page.waitForFunction(() => ATLAS_APP.graph());
ok((await now(page)).observe === 'example', 'and back');
await page.keyboard.press('2');
await page.waitForFunction(() => ATLAS_APP.state().view === 'worlds');
ok((await now(page)).compare === null, 'the Worlds view has no place for it, so it closes');
await page.close();
}

async function linksAndLimits() {
/* From the curve, and links. */
const e01 = await open();
await clickAt(e01, 'E01');
const card = (await now(e01)).text;
await e01.click('[data-act^="compare:classifier"]');
ok(/Return to E01/.test((await now(e01)).back) && (await now(e01)).observe === 'tether', 'the other end of the line opens the same square', (await now(e01)).back);
await see(e01, 'restrict');
await e01.goBack();
await closed(e01);
await settle(e01);
ok((await now(e01)).sel === 'E01' && (await now(e01)).text === card, 'and Back leads to the card of E01');
await e01.goForward();
await e01.waitForFunction(() => ATLAS_APP.state().compare === 'classifier');
ok((await now(e01)).observe === 'restrict', 'Forward finds the step again');
await e01.reload();
await e01.waitForFunction(() => window.ATLAS_APP?.ready && ATLAS_APP.square());
ok((await now(e01)).observe === 'restrict', 'a reload keeps it');
await e01.close();
for (const [hash, why] of [['#anchor=E04&compare=classifier&observe=nowhere', /nowhere/], ['#anchor=E02&compare=classifier', /starts at E04/], ['#anchor=E04&observe=square', /needs the name of its comparison/], ['#view=worlds&anchor=E04&compare=classifier', /opens in/]]) {
  const bad = await open(hash);
  ok(why.test((await now(bad)).text), 'a bad link says why: ' + hash, (await now(bad)).text.slice(0, 120));
  await bad.close();
}
const plain = await open('#anchor=E01');
await plain.click('[data-act^="compare:classifier"]');
await plain.click('#viewRoute');
await plain.selectOption('#routeSel', '');
const after = await now(plain);
ok(after.compare === null && after.sel === 'E01' && after.anchor === 'E01', 'the default route leaves nothing of the square behind', [after.sel, after.anchor]);
await plain.close();
const off = await open('#anchor=E04');
await off.uncheck('#previewOn');
await clickAt(off, 'arc:classif');
ok((await now(off)).compare === null && (await off.$$('[data-act^="compare:classifier"]')).length === 0, 'with the preview off the line is a line, and nothing is offered');
await off.close();

/* Accepted-only, leaks, portrait, reduced motion. */
const twice = await open('#anchor=E04');
const on = await twice.evaluate(() => ATLAS_APP.screenPos('arc:classif'));
for (const clickCount of [1, 2]) { await twice.mouse.click(on[0] - 35, on[1] + 1, { clickCount }); await twice.waitForTimeout(100); }
ok((await now(twice)).observe === 'tether', 'a double click on the line opens it at its first step', (await now(twice)).observe);
await twice.close();
const far = await open('#anchor=E04&compare=classifier&observe=square');
await far.check('#acceptedOnly');
const strict = await now(far);
ok(strict.said === 'unavailable' && /not accepted yet/.test(strict.text) && strict.drawn.cell === 'none' && !(await far.$('#insp .why')) && strict.asks === 0 && states(strict) === Array(5).fill('unavailable').join(), 'accepted-only: the card states nothing and says why, and no step is said to fail', [strict.said, states(strict)]);
ok(strict.drawn.arrows.every((a) => ['cut', 'waiting', 'none'].includes(a.look) && ['gray', 'quiet', 'blue', 'white'].includes(a.color)) && strict.drawn.nodes.P !== 'ok' && strict.drawn.nodes.U !== 'ok', 'accepted-only: no arrow arrives, and U and P are empty', [strict.drawn.nodes, strict.drawn.arrows]);
const line = await see(far, 'tether');
ok(drawn(line, 'cut') === 'over,classify' && !/the same as one such map/.test(line.text), 'accepted-only: the map that the line stands for does not arrive either', line.drawn.arrows);
const eg = await see(far, 'example');
ok(eg.drawn.equation === null && eg.drawn.chart === null && eg.drawn.ladder.length === 0 && !/8y/.test(eg.text.replace(/Evidence: .*/, '')), 'accepted-only: no number on the stage and none in the card', [eg.drawn.equation, eg.drawn.chart]);
const broken = await see(far, 'reversed');
ok(broken.said === 'unavailable' && !broken.drawn.arrows.some((a) => a.color === 'red'), 'accepted-only: a change is not blamed for what is only unsigned', broken.said);
await far.uncheck('#acceptedOnly');
ok(states(await see(far, 'square')) === FIVE(5), 'and everything returns');
const lap = async () => { for (const o of STOPS) { await far.click(`[data-act="observe:${o}"]`); await now(far); } };
await lap();
const p0 = await renderInfo(far);
await lap();
const p1 = await renderInfo(far);
ok(p1.geometries <= p0.geometries && p1.textures <= p0.textures, 'a second walk leaves no geometry or texture behind', [p0, p1]);
await far.setViewportSize({ width: 820, height: 1180 });
await settle(far);
const slim = await far.evaluate(() => ({ edge: document.querySelector('#side').getBoundingClientRect().left, x: ['chip:tether', 'chip:square', 'dot:O', 'dot:U', 'dot:E04'].map((i) => ATLAS_APP.screenPos(i)[0]) }));
ok(slim.x.every((v) => v > 0 && v < slim.edge - 10), 'portrait: both ends stay clear of the inspector', slim);
await far.close();
}

async function calmly() {
const calm = await browser.newContext({ viewport: { width: 1400, height: 820 }, reducedMotion: 'reduce' });
const still = await opener(calm, url).open('#anchor=E04');
const jump = await still.evaluate(() => { document.querySelector('[data-act^="compare:classifier"]').click(); const a = ATLAS_APP.square(); document.querySelector('[data-act="observe:square"]').click(); return [a, ATLAS_APP.square()].map((s) => [s.moving, s.tokens]); });
ok(j(jump) === j([[false, 0], [false, 0]]), 'reduced motion: every picture is at its end at once', jump);
await still.close();

/* From a step of the prime route through the menu, to the end, back again and home. */
const walk = await opener(calm, url).open('#view=route');
for (let i = 0; i < 3; i++) await walk.keyboard.press('ArrowRight');
const pos = () => walk.$eval('#routePos', (e) => e.textContent);
const [prime, at] = [await now(walk), await pos()];
await walk.focus('#routeSel');
await walk.selectOption('#routeSel', 'classifier');
const look = async () => { const s = await now(walk); return [s.observe, s.text, s.graph.wires, s.graph.stations]; };
const [there, home] = [[], []];
for (let i = 0; i < STOPS.length; i++) {
  there.push(await look());
  if (i < STOPS.length - 1) await (i % 2 ? walk.click('#routeNext') : walk.keyboard.press('ArrowRight'));
}
for (let i = 0; i < STOPS.length; i++) {
  home.unshift(await look());
  await walk.keyboard.press('ArrowLeft');
}
ok(j(there.map((s) => s[0])) === j(STOPS) && j(home) === j(there), 'Next and the arrow keys walk all fifteen steps, and backwards each one says and draws the same', there.map((s) => s[0]));
await walk.click('[data-act="return"]');
await closed(walk);
ok((await now(walk)).view === 'route' && at === 'Step 4 of 9' && (await pos()) === at && (await now(walk)).text === prime.text, 'Return leads back to the same step of the prime route', [at, await pos()]);
await calm.close();
}
await Promise.all([theSquare(), thePlaces(), theBreaks(), calmly(), theRoute(), linksAndLimits()]);

ok(errors.length === 0, 'no page errors', errors);
await browser.close();
quit();
process.exit(done('square'));
