#!/usr/bin/env node
/* What kind of object is E (VI01): one curve, its origin, and the classes it
   belongs to. Membership, the functor that forgets the origin and an inclusion
   are three different arrows, and only the functor changes the object.
   Real pointer and keyboard events; hooks only read state.
   Usage: node test/inclusions.mjs [--browser=chromium|webkit] [--port=8100] */
import { act, clickAt, cliArgs, counter, launch, opener, renderInfo, same, serve, settle } from './harness.mjs';

const args = cliArgs();
const { ok, done } = counter();
const { url, stop: quit } = await serve(args.port || 8100);
const browser = await launch(args.browser || 'chromium');
const ctx = await browser.newContext({ viewport: { width: 1400, height: 820 } });
const { open, errors } = opener(ctx, url);
const j = JSON.stringify;
const STOPS = ['member', 'forget', 'keep', 'move', 'genus', 'proper', 'scheme', 'cases', 'open', 'order'];
const now = async (p) => {
  await p.waitForFunction(() => !ATLAS_APP.classes()?.moving, null, { timeout: 8000 });
  return p.evaluate(() => ({
    ...ATLAS_APP.state(), drawn: ATLAS_APP.classes(), pose: ATLAS_APP.pose(),
    text: document.querySelector('#insp').textContent, live: document.querySelector('#live').textContent, said: document.querySelector('#insp .outcome')?.textContent ?? '',
    chips: document.querySelectorAll('#insp .chip5').length, asks: [...document.querySelectorAll('#insp .q')].map((e) => e.textContent),
    steps: [...document.querySelectorAll('#insp ol.nest > li')].map((e) => [e.getAttribute('aria-current') === 'step', e.textContent]),
    origin: document.querySelector('#insp .origin [aria-pressed="true"]')?.textContent ?? '', back: document.querySelector('[data-act="return"]')?.textContent ?? '',
  }));
};
const see = async (p, stop) => { await p.click(`[data-act="observe:${stop}"]`); return now(p); };
const lit = (s) => s.drawn.arrows.filter((a) => a.lit).map((a) => a.over + ' ' + a.look).join(', ');
const closed = (p) => p.waitForFunction(() => ATLAS_APP.state().compare === null);
const inside = ([x, y], r) => x * 1000 > r[0] && x * 1000 < r[2] && y * 1000 > r[1] && y * 1000 < r[3];

/* Four independent readers, side by side. */
async function thePath() {
/* From the pair to a scheme. Only one step changes the object. */
const page = await open();
await clickAt(page, 'E01');
await page.mouse.move(300, 760);
await page.mouse.down();
await page.mouse.move(360, 740, { steps: 4 });
await page.mouse.up();
await settle(page);
const start = await now(page);
/* The card is built anew under the pointer, so a double click must not press what stands there next. */
await page.dblclick('[data-act^="compare:inclusions"]');
const first = await now(page);
ok(first.view === 'scaffold' && first.anchor === 'E01' && first.observe === 'member' && /Return to E01/.test(first.back), 'the classes of E01 open on the scaffold', [first.view, first.anchor, first.observe]);
ok(j(await page.$$eval('#insp .obs [data-act]', (l) => l.map((b) => b.dataset.act.split(':')[1]))) === j(STOPS), 'ten steps stand in order');
ok(first.drawn.origin && first.origin === 'O is marked' && lit(first) === 'member dotted' && first.said === 'E01 is one object of its class', 'the pair is one object of its class, by a dotted line', [lit(first), first.said]);
ok(j(first.drawn.regions.map((r) => r.id)) === j(['schemes', 'finite-type', 'curves', 'genus-one']), 'the pairs are no region of the universe', first.drawn.regions);
ok(first.drawn.notes.filter((n) => n === '∈').length === 1 && first.asks.length === 0 && /curves with an origin: Pairs of a genus-one curve/.test(first.text) && /White frame: the class of this step/.test(first.text), 'one sign of membership, the class in words, and no question before anything has changed', first.drawn.notes);
ok(await page.$eval('#secLegend', (e) => e.style.display) === 'none', 'the legend of the scaffold is put away');
ok(/preview · signatures unreviewed/.test(first.text) && /0 of \d+ cited claims accepted/.test(first.text), 'the card says that nobody has reviewed it');

/* Forgetting the origin with the switch in the card. */
await page.click('#insp .origin [aria-pressed="false"]');
const gone = await now(page);
ok(gone.observe === 'forget' && !gone.drawn.origin && gone.origin === 'O is forgotten' && lit(gone) === 'curve double, under dotted', 'the switch forgets the origin, and the arrow becomes a double one', [gone.observe, lit(gone)]);
ok(gone.said === 'the object changes: O is no longer marked' && /its curve C/.test(gone.steps[2][1]) && /the object changes/.test(gone.steps[2][1]), 'the card says that the object changes', gone.steps[2]);
ok(j(gone.steps.map((s) => s[0])) === j([false, true, true, true, false, false, false]) && gone.steps.filter((s) => /the object changes/.test(s[1])).length === 1, 'one step of the path changes the object, and only one', gone.steps.map((s) => s[1]));
ok(/Different maps stay differentfaithful · claim 0337yes/.test(gone.text) && /comes from a map of pairsfull · claim 0338no/.test(gone.text) && /are isomorphicessentially injective · claim 0339yes/.test(gone.text) && /is reachedessentially surjective · claim 0340no/.test(gone.text), 'four facts about the functor, each with its claim', gone.text.slice(0, 900));
ok(gone.drawn.examples.includes('D') && /D has no rational point/.test(gone.text), 'the curve D stands among the curves of genus one, and no pair leads to it', gone.drawn.examples);

/* Along the inclusions the dot stays where it is, and the frame grows. */
const spot = gone.drawn.points.E;
let frame = gone.drawn.frame;
for (const [stop, over, to, control] of [['genus', 'genus', 'smooth projective curves', 'P1'], ['proper', 'proper', 'finite type', 'A1'], ['scheme', 'scheme', 'schemes over ℚ', 'Qt']]) {
  const s = await see(page, stop);
  const f = s.drawn.frame;
  ok(lit(s) === over + ' hook' && /^the object stays, and /.test(s.said), `${stop}: a thin arrow with a hook, and the object stays`, [lit(s), s.said]);
  ok(j(s.drawn.points.E) === j(spot) && f[0] < frame[0] && f[1] < frame[1] && f[2] > frame[2] && f[3] > frame[3], `${stop}: the dot has not moved, the frame has grown`, [frame, f]);
  ok(s.drawn.examples.includes(control) && inside(s.drawn.points[control], f) && !inside(s.drawn.points[control], frame) && s.steps.some(([on, t]) => on && t.includes('lies inside the class ' + to)), `${stop}: the converse fails, and its example stands in between`, s.steps.filter((x) => x[0]));
  ok(s.asks.length === 3 && s.chips === 5 && s.drawn.examples.includes('D'), `${stop}: three answers and five principles, and D is still in sight`);
  frame = f;
}

/* The maps, apart from the objects. */
const keep = await see(page, 'keep');
ok(keep.drawn.picture === 'curve' && keep.drawn.origin && /2 automorphisms over ℚ keep O/.test(keep.said) && keep.drawn.notes.includes('(x, y) ↦ (x, −y)') && keep.drawn.notes.includes('this one and the identity') && keep.steps.length === 0, 'with the origin marked the curve has two automorphisms', [keep.said, keep.drawn.notes]);
await clickAt(page, 'chip:move');
const move = await now(page);
ok(move.observe === 'move' && !move.drawn.origin && /8 automorphisms over ℚ, and 6 of them move O/.test(move.said) && move.drawn.notes.includes('8 automorphisms over ℚ, 6 move O') && move.drawn.notes.includes('(x, y) ↦ (−1/x, y/x²)') && move.drawn.notes.includes('this one sends O to (0, 0)'), 'without the mark there are eight, among them a translation', [move.observe, move.said]);
ok(/Adding \(0, 0\)leads toO\(0, 0\)\(0, 0\)O\(1, 0\)\(−1, 0\)\(−1, 0\)\(1, 0\)/.test(move.text), 'where the four rational points go');
ok(j(await page.evaluate(() => document.querySelector('#insp .origin [aria-pressed="true"]').dataset.act)) === j('origin:gone'), 'the switch knows its place on this picture too');
await page.click('[data-act="origin:kept"]');
ok((await now(page)).observe === 'keep', 'marking the origin again leads back to the two maps');
await see(page, 'proper');
const turns = [];
for (const press of ['card', 'card', 'stage', 'stage']) {
  if (press === 'card') await page.click('#insp .origin [aria-pressed="false"]');
  else await clickAt(page, 'chip:origin');
  turns.push((await now(page)).observe);
}
ok(j(turns) === j(['member', 'proper', 'member', 'proper']), 'the switch used twice leads back to the step it came from, in the card and on the stage', turns);
await see(page, 'keep');
/* The switch keeps the keyboard's place, wherever it leads. */
const held = [];
for (const key of ['gone', 'kept', 'gone']) {
  await page.focus(`[data-act="origin:${key}"]`);
  await page.keyboard.press('Enter');
  held.push((await now(page)).observe + ' ' + (await page.evaluate(() => document.activeElement?.dataset?.act)));
}
ok(j(held) === j(['move origin:gone', 'keep origin:kept', 'move origin:gone']), 'the origin switch keeps the focus', held);
await see(page, 'keep');

/* Keyboard, narration, camera. */
const pose = (await now(page)).pose;
await page.focus('#viewScaffold');
await page.keyboard.press(']');
const kb = await now(page);
ok(kb.observe === 'move' && /O is forgotten\./.test(kb.live) && /Maps that move the origin/.test(kb.live) && same(kb.pose, pose), 'the bracket keys step, the step is announced, the camera stays', kb.live.slice(0, 120));
await see(page, 'forget');
ok(/Double arrow: a functor, and the object changes/.test((await now(page)).live), 'the kind of the arrow is announced');
await see(page, 'genus');
ok(/Hooked arrow: an inclusion, and the object stays/.test((await now(page)).live), 'and that an inclusion changes nothing');

/* Return. A double click goes back once, and its second half presses nothing on the card below. */
await page.dblclick('[data-act="return"]');
await closed(page);
await settle(page);
const back = await now(page);
ok(back.view === 'scaffold' && back.sel === 'E01' && same(back.pose, start.pose) && back.text === start.text && back.drawn === null, 'Return leads to the scaffold, exactly as it was left', [back.view, back.sel]);
ok(await page.$eval('#secLegend', (e) => e.style.display) === '', 'and its legend is back');
/* By keyboard the reader stays at the card, whether the picture opens or closes. */
const spots = [];
for (const what of ['[data-act^="compare:inclusions"]', '[data-act="return"]']) {
  await page.focus('#insp ' + what);
  await page.keyboard.press('Enter');
  await (spots.length ? closed(page) : now(page));
  spots.push(await page.evaluate(() => document.activeElement?.id));
}
ok(j(spots) === j(['insp', 'insp']), 'opening and closing by keyboard keep the reader at the card', spots);
await page.close();
}

async function theOverlaps() {
/* Two properties at once: decided, open, and as an order. */
const page = await open('#anchor=E01&compare=inclusions&observe=cases');
const four = await now(page);
const cells = await page.$$eval('#insp table.cases tbody td', (l) => l.map((c) => c.querySelector('b').textContent));
ok(j(cells) === j(['E', 'D', 'ℙ¹', 'N']) && ['E', 'D', 'P1', 'N'].every((e) => four.drawn.examples.includes(e)), 'genus one and a rational point: each of the four cases has an example', cells);
const cut = four.drawn.frame;
ok(inside(four.drawn.points.E, cut) && ['D', 'P1', 'N'].every((e) => !inside(four.drawn.points[e], cut)) && !four.drawn.open, 'the common region holds the joint witness and none of the others', cut);
ok(four.drawn.arrows.every((a) => a.look !== 'hook') && lit(four) === '', 'an overlap is no inclusion, so no hook is drawn', four.drawn.arrows);

const open1 = await see(page, 'open');
const empty = Object.entries(open1.drawn.points).filter(([e, p]) => open1.drawn.examples.includes(e) && inside(p, open1.drawn.frame));
ok(open1.drawn.open && open1.drawn.notes.includes('?') && empty.length === 0, 'the open overlap has a question mark and no example', [open1.drawn.notes, empty]);
ok(open1.said === 'open: nobody knows whether they overlap' && /As of December 2026 nobody knows/.test(open1.text) && /neither that it is empty nor that something lies in it/.test(open1.text), 'and the card says that nobody has decided it', open1.said);
ok(/mathematics open/.test(open1.text) && /\?nobody knows/.test(open1.text) && /mathematics established/.test(four.text), 'its status is open, while the other steps are established');

await clickAt(page, 'chip:order');
const order = await now(page);
ok(order.drawn.picture === 'order' && order.drawn.lines === 6 && order.said === 'E lies in all 6 classes' && order.drawn.notes.includes('E'), 'the order has six classes and six lines, and E stands in the lowest', [order.drawn.lines, order.said]);
ok(await page.$$eval('#insp ul.nest > li', (l) => l.length) === 6 && !/rank/.test(await page.$eval('#insp ul.nest', (e) => e.textContent)), 'the lines stand there as sentences, without the undecided class');
ok(j(order.drawn.arrows.map((a) => [a.over, a.look])) === j([['forget', 'double']]) && order.drawn.notes.includes('forget the origin'), 'the functor leads into the order and is none of its lines', order.drawn.arrows);

/* Dots and names on the stage lead to their step. */
await see(page, 'cases');
await clickAt(page, 'dot:P1');
ok((await now(page)).observe === 'genus', 'ℙ¹ leads to the step it settles');
await clickAt(page, 'dot:Qt');
ok((await now(page)).observe === 'scheme', 'Spec ℚ(t) leads to the last inclusion');
const table = await page.evaluate(() => { document.querySelector('#insp details[data-key="classes"]').open = true; return [...document.querySelectorAll('#insp details[data-key="classes"] tbody tr')].map((r) => [...r.children].map((c) => c.textContent).join(' ')); });
ok(table.length === 7 && table[0].startsWith('E yes') && table[5] === '𝔸¹ – – – no yes' && table[6] === 'Spec ℚ(t) – – – no no' && table[4].startsWith('Γ no ·'), 'the table answers yes or no only where the question makes sense and a claim or an inclusion answers it', table);
await page.close();
}

async function linksAndViews() {
/* Links, reload, other views. */
const far = await open('#anchor=E01&compare=inclusions&observe=proper');
const s = await now(far);
ok(s.view === 'scaffold' && s.observe === 'proper' && /Projective curves have finite type/.test(s.text), 'a link opens its step');
await far.reload();
await far.waitForFunction(() => window.ATLAS_APP?.ready && ATLAS_APP.classes());
ok((await now(far)).observe === 'proper' && (await now(far)).text === s.text, 'a reload keeps the step');
await far.keyboard.press('2');
await far.waitForFunction(() => ATLAS_APP.state().view === 'worlds');
const other = await now(far);
ok(other.compare === null && other.drawn === null, 'the Worlds view has no place for it, so it closes', [other.view, other.compare]);
await far.keyboard.press('1');
ok((await now(far)).compare === null && (await now(far)).sel === 'E01', 'and the scaffold shows the curve again');
await far.close();

/* From the card of E01 over the Route view, and back to that card. */
const way = await open('#view=route');
await way.fill('#search', 'E01');
await way.keyboard.press('Enter');
await way.waitForSelector('#insp [data-act^="compare:inclusions"]');
const card = (await now(way)).text;
await way.click('[data-act^="compare:inclusions"]');
await now(way);
/* Back right after a step loses nothing. */
await way.evaluate(() => { document.querySelector('[data-act="observe:cases"]').click(); history.back(); });
await closed(way);
const again = await now(way);
ok(again.view === 'route' && again.sel === 'E01' && again.text === card, 'Back leads to the card of E01 over the Route view', [again.view, again.sel, again.text.slice(0, 60)]);
await way.goForward();
await way.waitForFunction(() => ATLAS_APP.state().compare === 'inclusions');
ok((await now(way)).observe === 'cases', 'and Forward finds the last step, even when Back followed it at once');
await way.close();

/* From a realization and back. */
const real = await open();
await clickAt(real, 'E01');
await act(real, 'follow:ladic');
const e06 = await now(real);
await real.click('[data-act^="return"]');
await settle(real);
await real.click('[data-act^="compare:inclusions"]');
await see(real, 'forget');
await real.click('[data-act="return"]');
await closed(real);
await settle(real);
await act(real, 'follow:ladic');
ok((await now(real)).text === e06.text, 'the branches of E01 are as they were before', e06.sel);
await real.close();

for (const [hash, why] of [['#anchor=E01&compare=inclusions&observe=nowhere', /nowhere/], ['#anchor=E04&compare=inclusions', /starts at E01/], ['#view=worlds&anchor=E01&compare=inclusions', /opens in the scaffold view/]]) {
  const bad = await open(hash);
  ok(why.test((await now(bad)).text), 'a bad link says why: ' + hash, (await now(bad)).text.slice(0, 120));
  await bad.close();
}
const off = await open('#anchor=E01');
await off.uncheck('#previewOn');
ok((await off.$$('[data-act^="compare:inclusions"]')).length === 0, 'with the preview off nothing is offered');
await off.check('#previewOn');
await off.click('[data-act^="compare:inclusions"]');
await now(off);
await off.click('[data-act="return"]');
await closed(off);
await off.uncheck('#previewOn');
await off.goForward();
await off.waitForFunction(() => /switched off/.test(document.querySelector('#insp').textContent));
ok((await now(off)).compare === null, 'and Forward does not open it again');
await off.close();
}

async function limits() {
/* Accepted-only, leaks, portrait, reduced motion. */
const far = await open('#anchor=E01&compare=inclusions&observe=genus');
await far.check('#acceptedOnly');
const strict = await now(far);
ok(j(strict.drawn.regions.filter((r) => r.solid).map((r) => r.id)) === j(['schemes']) && strict.drawn.arrows.every((a) => !a.ok && !a.lit), 'accepted-only: every boundary is dashed and every arrow breaks off', [strict.drawn.regions, strict.drawn.arrows]);
ok(strict.said === 'unavailable' && /not accepted yet/.test(strict.text) && !(await far.$('#insp .why')) && !(await far.$('#insp .q')), 'accepted-only: the card states nothing and says why', strict.said);
const [cases, undecided, order] = [await see(far, 'cases'), await see(far, 'open'), await see(far, 'order')];
ok(undecided.said === 'unavailable' && order.said === 'unavailable', 'accepted-only: an open question and the order need accepted claims as well');
ok(!/four pairs lie/.test(cases.text) && !/An open overlap says/.test(undecided.live), 'accepted-only: the limit of a step goes with its claims, in the card and in the narration', undecided.live);
ok(!cases.drawn.regions.some((r) => r.id === 'rational-point' && r.solid) && !cases.drawn.examples.some((e) => ['D', 'N', 'P1'].includes(e)) && !undecided.drawn.notes.includes('?') && !order.drawn.notes.some((n) => /ℙ¹|beside each line/.test(n)), 'accepted-only: the stage draws no solid second region, no question mark and no example beside a line', [cases.drawn.regions, undecided.drawn.notes, order.drawn.notes]);
const [two, eight] = [await see(far, 'keep'), await see(far, 'move')];
ok([two, eight].every((s) => s.drawn.notes.length === 2 && !s.drawn.notes.some((n) => /↦|automorphisms/.test(n))), 'accepted-only: the stage shows the curve without a map and without a number', [two.drawn.notes, eight.drawn.notes]);
ok(await far.$$eval('#insp details[data-key="classes"] td', (l) => l.length) === 0 && /Unavailable: CLM-0341/.test(await far.$eval('#insp details[data-key="classes"]', (e) => e.textContent)), 'accepted-only: the table of examples gives no answers and says why');
await far.uncheck('#acceptedOnly');
ok((await see(far, 'genus')).drawn.regions.every((r) => r.solid), 'and everything returns');
const lap = async () => { for (const o of STOPS) { await far.click(`[data-act="observe:${o}"]`); await now(far); } };
await lap();
const p0 = await renderInfo(far);
for (let i = 0; i < 2; i++) await lap();
const p1 = await renderInfo(far);
ok(p1.geometries <= p0.geometries && p1.textures <= p0.textures, 'repeated walks leave no geometry or texture behind', [p0, p1]);
await far.setViewportSize({ width: 820, height: 1180 });
await settle(far);
const slim = await far.evaluate(() => ({ edge: document.querySelector('#side').getBoundingClientRect().left, x: ['chip:member', 'chip:genus', 'dot:Qt'].map((i) => ATLAS_APP.screenPos(i)[0]) }));
ok(slim.x.every((v) => v > 0 && v < slim.edge - 10), 'portrait: both ends stay clear of the inspector', slim);
await far.close();
const calm = await browser.newContext({ viewport: { width: 1400, height: 820 }, reducedMotion: 'reduce' });
const still = await opener(calm, url).open('#anchor=E01&compare=inclusions&observe=member');
const jump = await still.evaluate(() => { document.querySelector('[data-act="observe:forget"]').click(); return ATLAS_APP.classes(); });
ok(jump.moving === false && jump.frame.length === 4 && !jump.origin, 'reduced motion: the frame is at its end at once');
await calm.close();
}
await Promise.all([thePath(), theOverlaps(), linksAndViews().then(limits)]);

ok(errors.length === 0, 'no page errors', errors);
await browser.close();
quit();
process.exit(done('inclusions'));
