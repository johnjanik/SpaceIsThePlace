/* VI01 exit tests: E and the classes it lies in. The arrow changes its type at
   forgetting, a boundary needs a claim, an open overlap stays open, and the
   order shows no line twice. No DOM. */
import { strict as assert } from 'node:assert';
import test from 'node:test';
import {
  HOME, above, claimVerdict, compareAt, comparisonStops, decodeNav, encodeNav, follow, hasse, inclusionSet, inclusions, inclusionsAt, liesIn, origin, pick,
  realPieces, reviveNav, stepObservation, validateEvidence, visit, workedCurve, type AtlasData, type InclusionSet, type PlanePoint,
} from '../src/index.js';
import { changed, load, sign } from './atlas.js';

const data = load();
const at = (stop: string, d = data, filter: 'reviewed' | 'accepted' = 'reviewed') => inclusions(d, 'inclusions', stop, filter)!;
const STOPS = ['member', 'forget', 'keep', 'move', 'genus', 'proper', 'scheme', 'cases', 'open', 'order'];
const ROW = (s: InclusionSet, over: string) => s.links.find((l) => l.over === over)!;
/** The problems of an altered packet. */
const broken = (f: (s: InclusionSet, d: AtlasData) => void) => validateEvidence(changed((d) => f(inclusionSet(d, 'inclusions')!, d))).join(' · ');

test('inclusions: the path from E to a scheme changes its arrow at forgetting', () => {
  const v = at('forget');
  assert.deepEqual(validateEvidence(data), []);
  assert.deepEqual(v.links.map((l) => [l.from, l.arrow, l.to, l.verdict.ok]), [
    ['E01', 'member', 'pointed', true],
    ['pointed', 'forget', 'genus-one', true],
    ['E01', 'value', 'C', true],
    ['C', 'member', 'genus-one', true],
    ['genus-one', 'inside', 'curves', true],
    ['curves', 'inside', 'finite-type', true],
    ['finite-type', 'inside', 'schemes', true],
  ]);
  assert.equal(v.link!.over, 'forget');
  assert.deepEqual(v.stop.links, ['forget', 'curve', 'under']);
  assert.deepEqual(v.facts.map((f) => [f.predicate, f.yes]), [['faithful-on', true], ['full-on', false], ['essentially-injective-on', true], ['essentially-surjective-on', false]]);
  assert.deepEqual(v.regions.map((r) => r.id), ['schemes', 'finite-type', 'curves', 'genus-one']);
  assert.ok(!v.regions.some((r) => r.id === 'pointed'), 'curves with an origin are no region of the universe');
  assert.deepEqual([v.preview, v.accepted], [true, 0]);
  assert.deepEqual(v.set.stops.map((s) => s.id), STOPS);
  for (const s of STOPS) assert.equal(!!at(s).link, !!at(s).stop.path, s);
  assert.equal(inclusions(data, 'inclusions', 'nowhere'), null);
  assert.equal(inclusions(data, 'twist', 'j'), null);
  assert.deepEqual(['E01', 'E02', 'E04'].map((r) => inclusionsAt(data, r).length), [1, 0, 0]);
});

test('inclusions: a decided overlap has a joint witness, an open one says so', () => {
  const cases = at('cases').overlap!;
  assert.deepEqual([cases.open, cases.both, cases.firstOnly, cases.secondOnly, cases.neither, cases.verdict.ok], [false, 'E', 'D', 'P1', 'N', true]);
  const open = at('open');
  assert.deepEqual([open.overlap!.open, open.overlap!.both, open.verdict.ok], [true, null, true]);
  assert.match(claimVerdict(data.evidence!, 'CLM-0345').reason, /CLM-0345 is unknown, not established/, 'and it supports nothing');
  assert.match(claimVerdict(data.evidence!, 'CLM-0344', 'reviewed', 'unknown').reason, /CLM-0344 is established, not unknown/);
  assert.match(at('open', changed((d) => { d.evidence!.claims['CLM-0346'].mathStatus = 'unknown'; })).verdict.reason, /needs CLM-0346 is unknown/, 'what an open question rests on is not open');
  assert.match(broken((s) => { s.overlaps[1].both = 'E'; }), /open: a decided overlap has a joint witness, and an open one has none/);
  assert.match(broken((s) => { s.overlaps[0].both = null; }), /cases: a decided overlap has a joint witness/);
  assert.match(broken((s) => { s.overlaps[0].both = 'D'; }), /cases: the joint witness is wrong/);
  assert.match(broken((s) => { s.examples[0].in['rank-100'] = true; }), /open: the joint witness is wrong/);
  assert.match(broken((s) => { s.overlaps[0].neither = 'P1'; }), /cases: an example stands in the wrong corner/);
});

test('inclusions: a reversed inclusion, a borrowed boundary and a circle fail', () => {
  assert.match(broken((s) => { Object.assign(ROW(s, 'genus'), { from: 'curves', to: 'genus-one' }); }), /genus: no claim puts curves inside genus-one/);
  assert.match(broken((s) => { ROW(s, 'genus').steps = ['ET01.full-subcategory-of']; }), /genus: no claim puts genus-one inside curves/);
  assert.match(broken((s) => { ROW(s, 'forget').steps = ['ET01.subclass-of']; }), /forget: only a property of the common universe has a boundary/);
  assert.match(broken((s) => { ROW(s, 'genus').outside = 'D'; }), /genus: needs an example that lies only in curves/);
  assert.match(broken((s) => { s.links.push({ ...ROW(s, 'scheme'), over: 'back', from: 'schemes', to: 'curves' }); }), /the inclusions run in a circle/);
  /* The pair is no scheme and its curve is no pair. The functor has one value at E01. */
  assert.match(broken((s) => { ROW(s, 'member').to = 'genus-one'; }), /member: E01 is no member of genus-one/);
  assert.match(broken((s) => { ROW(s, 'under').to = 'pointed'; }), /under: C is no member of pointed/);
  assert.match(broken((s) => { ROW(s, 'curve').to = 'genus-one'; }), /curve: must be the value of forget-origin at E01/);
  assert.match(broken((s) => { s.links = s.links.filter((l) => l.over !== 'curve'); }), /needs one functor, its value at the anchor/);
  assert.match(broken((s, d) => { d.evidence!.claims['CLM-0338'].value = 'true'; }), /a functor forgets structure when it is faithful and not full/);
  assert.match(broken((s) => { ROW(s, 'genus').steps = ['ET10.classifying-map']; }), /genus: ET10.classifying-map draws no link here/);
  assert.match(broken((s) => { ROW(s, 'member').witness = []; }), /member: needs a witness/);
  assert.match(broken((s) => { s.functor.facts['faithful-on'] = 'CLM-0340'; }), /CLM-0340 does not say whether forget-origin is faithful/);
  assert.match(broken((s, d) => { d.evidence!.claims['CLM-0339'].value = 'yes'; }), /CLM-0339 does not say whether forget-origin is essentially-injective/);
  assert.match(broken((s, d) => { d.evidence!.claims['CLM-0340'].value = 'true'; }), /forget-origin misses D, so it is not essentially surjective/);
  assert.match(broken((s) => { s.examples[1].in.curves = false; }), /D lies in genus-one but not in a larger class/);
  assert.match(broken((s) => { s.stops[0].toggle = 'keep'; }), /member: the switch does not change the origin/);
  assert.match(broken((s) => { s.stops[1].path!.chips.pop(); }), /forget: a stop has one chip per principle, in order/);
});

test('inclusions: the drawing says what the examples say', () => {
  assert.deepEqual(STOPS.map((s) => at(s).shown.join(' ')), ['E P1 A1 Qt', 'E P1 A1 Qt D', 'E P1 A1 Qt', 'E P1 A1 Qt D', 'E P1 A1 Qt D', 'E P1 A1 Qt D', 'E P1 A1 Qt D', 'E P1 A1 Qt D N', 'E P1 A1 Qt D G', 'E P1 A1 Qt D'], 'D has no origin to mark, and it stays in sight once the origin is forgotten');
  assert.match(broken((s) => { s.layout.examples.D = [60, 20]; }), /the drawing puts D on the wrong side of rational-point/);
  assert.match(broken((s) => { s.layout.regions.curves[0] = -240; }), /the drawing puts curves outside of finite-type/);
  assert.match(broken((s) => { s.layout.regions.pointed[2] = -200; }), /the drawing puts pointed into the universe/);
  assert.match(broken((s) => { s.layout.regions = { ...s.layout.regions, pointed: undefined! }; }), /the drawing leaves out pointed/);
});

test('inclusions: a point outside of a class lies outside of every smaller one, and nothing else is guessed', () => {
  const set = inclusionSet(data, 'inclusions')!;
  const row = (e: string) => ['genus-one', 'rational-point', 'rank-100', 'curves', 'finite-type', 'schemes'].map((k) => ({ true: 'yes', false: 'no', null: '·' })[String(liesIn(set, e, k)) as 'true']).join(' ');
  assert.deepEqual(set.examples.map((e) => [e.id, row(e.id)]), [
    ['E', 'yes yes no yes yes yes'], ['D', 'yes no no yes yes yes'], ['P1', 'no yes no yes yes yes'], ['N', 'no no no yes yes yes'],
    ['G', 'no · yes yes yes yes'], ['A1', 'no no no no yes yes'], ['Qt', 'no no no no no yes'],
  ]);
  assert.equal(liesIn(set, 'E', 'pointed'), null, 'a curve is no pair, and the question has no answer here');
  /* The table counts when every claim behind it does, whatever the step is about. */
  for (const s of STOPS) {
    assert.deepEqual(at(s).table, { ok: true, reason: '' }, s);
    assert.match(at(s, data, 'accepted').table.reason, /CLM-0341 is not accepted yet/, s);
  }
  assert.match(at('member', changed((d) => { d.evidence!.claims['CLM-0350'].mathStatus = 'unknown'; })).table.reason, /CLM-0350 is unknown/);
});

test('inclusions: the drawn points lie on the curve, and the translation exchanges its two real pieces', () => {
  /* Adding (0, 0) on y² = x³ + ax: the third point on the line through both, with the sign of y turned. */
  const addHalfPoint = (a: number, [x, y]: PlanePoint): PlanePoint => (x === Infinity ? [0, 0] : x === 0 ? [Infinity, Infinity] : [a / x, (-a * y) / x ** 2]);
  const on = ([x, y]: PlanePoint) => x === Infinity || Math.abs(y * y - (x ** 3 - x)) < 1e-9 * Math.max(1, Math.abs(x) ** 3);
  const [oval, branch] = realPieces(-1);
  assert.ok([...oval, ...branch].every(on));
  assert.ok(oval.every(([x]) => x >= -1 && x <= 0) && branch.every(([x]) => x >= 1 - 1e-12));
  assert.deepEqual([oval[0][0], oval[48].map(Math.abs), branch[0][0], branch[48]], [-1, [0, 0], 1, [Infinity, Infinity]]);
  for (const [from, other] of [[oval, (x: number) => x >= 1 - 1e-12], [branch, (x: number) => x >= -1 - 1e-12 && x <= 0]] as const)
    for (const p of from.filter(([x]) => Math.abs(x) > 1e-3 && x < 1e3)) {
      const q = addHalfPoint(-1, p);
      assert.ok(on(q) && other(q[0]), String(p));
      const back = addHalfPoint(-1, q);
      assert.ok(Math.abs(back[0] - p[0]) < 1e-9 * Math.max(1, p[0]) && Math.abs(back[1] - p[1]) < 1e-6 * Math.max(1, Math.abs(p[1])));
    }
  /* The same translation as in the table of the four rational points. */
  assert.deepEqual([addHalfPoint(-1, [Infinity, Infinity]), addHalfPoint(-1, [0, 0]), addHalfPoint(-1, [1, 0]), addHalfPoint(-1, [-1, 0])], [[0, 0], [Infinity, Infinity], [-1, 0], [1, 0]]);
  assert.equal(at('move').map, '(x, y) ↦ (−1/x, y/x²)');
});

test('inclusions: the order shows every line once', () => {
  const set = inclusionSet(data, 'inclusions')!;
  const v = at('order').order;
  assert.deepEqual(v.nodes.map((n) => [n.id, n.level]), [['schemes', 0], ['finite-type', 1], ['curves', 2], ['genus-one', 3], ['rational-point', 3], ['cases', 4]]);
  assert.deepEqual(v.lines.map((l) => [l.from, l.to, l.outside, l.verdict.ok]), [
    ['cases', 'genus-one', 'D', true],
    ['cases', 'rational-point', 'P1', true],
    ['genus-one', 'curves', 'P1', true],
    ['rational-point', 'curves', 'N', true],
    ['curves', 'finite-type', 'A1', true],
    ['finite-type', 'schemes', 'Qt', true],
  ]);
  for (const l of v.lines) {
    const e = set.examples.find((x) => x.id === l.outside)!;
    const has = (k: string) => (k === 'cases' ? e.in['genus-one'] && e.in['rational-point'] : e.in[k]);
    assert.deepEqual([has(l.to), !!has(l.from)], [true, false], `${l.outside} lies only in ${l.to}`);
  }
  assert.match(broken((s) => { s.order.push(['genus-one', 'schemes']); }), /the drawn order is not the verified one/);
  assert.match(broken((s) => { s.order.splice(1, 1); }), /the drawn order is not the verified one/);
  assert.match(broken((s) => { s.order.pop(); }), /the order leaves out a class/);
  assert.match(broken((s) => { s.order.push(['rank-100', 'curves']); }), /the order holds two classes whose overlap is open/);
  /* The reduction on its own. */
  assert.deepEqual(hasse([['a', 'b'], ['b', 'c'], ['a', 'c'], ['a', 'b']]), [['a', 'b'], ['b', 'c']]);
  assert.deepEqual(hasse([['a', 'b'], ['a', 'c'], ['b', 'd'], ['c', 'd'], ['a', 'd']])!.length, 4);
  assert.equal(hasse([['a', 'b'], ['b', 'c'], ['c', 'a']]), null);
  assert.equal(hasse([['a', 'a']]), null);
  assert.deepEqual([...above([['a', 'b'], ['b', 'c'], ['x', 'c']], 'a')].sort(), ['b', 'c']);
});

test('inclusions: the worked curve, calculated a second time', () => {
  const c = workedCurve(-1)!;
  assert.deepEqual(c.points, ['O', '(0, 0)', '(1, 0)', '(−1, 0)']);
  assert.deepEqual([c.moves['(0, 0)'], c.moves['(1, 0)'], c.moves['(−1, 0)']], [[1, 0, 3, 2], [2, 3, 0, 1], [3, 2, 1, 0]]);
  assert.deepEqual([c.kept, c.free], [2, 8]);
  assert.deepEqual([workedCurve(1), workedCurve(-2)], [null, null], 'no claim about curves with other points of order two');
  /* No further rational point x = m/e² of small height, and the formula of the translation. */
  const square = (n: number) => n >= 0 && Number.isInteger(Math.sqrt(n));
  const xs = new Set<number>();
  for (let e = 1; e <= 12; e++) for (let m = -400; m <= 400; m++) if (square(m * (m * m - e ** 4))) xs.add(m / e ** 2);
  assert.deepEqual([...xs].sort((a, b) => a - b), [-1, 0, 1]);
  for (const x of [1, -1]) assert.equal(c.points[c.moves['(0, 0)'][c.points.indexOf(`(${x}, 0)`.replace('-', '−'))]], `(${-1 / x}, 0)`.replace('-', '−'));
  assert.match(broken((s) => { s.worked.moves = [0, 1, 2, 3]; }), /the two calculations of the worked curve disagree/);
  assert.match(broken((s) => { s.worked.counts.free = 4; }), /the two calculations of the worked curve disagree/);
});

test('inclusions: a blocked claim takes its boundary with it, and nothing counts as accepted before a signature', () => {
  const d = changed((x) => Object.assign(x.evidence!.claims['CLM-0342'], { editStatus: 'blocked', reason: 'recount' }));
  assert.deepEqual(at('genus', d).links.map((l) => l.verdict.ok), [true, true, true, true, true, false, true]);
  assert.deepEqual(at('genus', d).regions.map((r) => [r.id, r.verdict.ok]), [['schemes', true], ['finite-type', false], ['curves', true], ['genus-one', true]]);
  assert.match(at('proper', d).verdict.reason, /CLM-0342 is blocked: recount/);
  assert.ok(at('member', data, 'accepted').links.every((l) => !l.verdict.ok));
  const signed = sign(load());
  for (const s of STOPS) {
    assert.deepEqual(at(s, signed, 'accepted').links.map((l) => l.verdict), at(s, signed).links.map((l) => l.verdict), s);
    assert.ok(at(s, signed, 'accepted').verdict.ok && !at(s, data, 'accepted').verdict.ok, s);
  }
  for (const s of ['keep', 'move']) assert.ok(['CLM-0348', 'CLM-0349'].every((c) => at(s).claims.includes(c)), 'the evidence list names every claim of the card');
  /* Each number of automorphisms has a claim of its own, and the larger one rests on the smaller. */
  const half = sign(load());
  half.evidence!.claims['CLM-0349'].editStatus = 'reviewer-ready';
  assert.deepEqual([at('keep', half, 'accepted').verdict.ok, at('keep', half, 'accepted').counts.kept.ok, at('keep', half, 'accepted').counts.free.ok], [true, true, false]);
  assert.ok(at('open', signed, 'accepted').overlap!.open && !claimVerdict(signed.evidence!, 'CLM-0345', 'accepted').ok, 'a signature does not decide an open question');
});

test('inclusion state: opens on the scaffold at E01, switches the origin, closes elsewhere', () => {
  const start = pick(data, HOME, 'E01');
  const open = compareAt(data, start, 'inclusions').nav;
  assert.deepEqual([open.view, open.anchor, open.focus, open.compare, open.observe], ['scaffold', 'E01', 'E01', 'inclusions', 'member']);
  for (const view of ['worlds', 'route', 'wheel'] as const) {
    assert.equal(compareAt(data, { ...start, view }, 'inclusions').nav.view, 'scaffold', view);
    assert.deepEqual([visit(data, open, view).view, visit(data, open, view).compare, visit(data, open, view).focus], [view, null, 'E01']);
  }
  assert.deepEqual(visit(data, open, 'scaffold'), open);
  assert.equal(compareAt(data, open, 'twist').nav.view, 'worlds');
  const flip = (n: typeof open) => compareAt(data, n, 'inclusions', at(n.observe!).stop.toggle).nav;
  assert.deepEqual([flip(open).observe, flip(flip(open)).observe], ['forget', 'member']);
  for (const s of STOPS) {
    const n = compareAt(data, start, 'inclusions', s).nav;
    assert.notEqual(at(flip(n).observe!).stop.origin, at(s).stop.origin, s);
    assert.deepEqual(decodeNav(data, encodeNav(n)), { nav: n, problems: [] });
    assert.deepEqual(reviveNav(data, n), { nav: n, problems: [] });
  }
  assert.equal(encodeNav(open), 'anchor=E01&compare=inclusions&observe=member');
  assert.equal(stepObservation(data, compareAt(data, start, 'inclusions', 'order').nav, 1).observe, 'member');
  assert.deepEqual(comparisonStops(data, 'inclusions')!.stops, STOPS);
  assert.match(compareAt(data, pick(data, HOME, 'E04'), 'inclusions').problem, /starts at E01/);
  assert.match(decodeNav(data, 'anchor=E01&compare=inclusions&observe=nowhere').problems.join(), /no observation nowhere/);
  const wheel = decodeNav(data, 'view=wheel&anchor=E01&compare=inclusions');
  assert.deepEqual([wheel.nav.view, wheel.nav.observe, wheel.problems], ['scaffold', 'member', ['This comparison opens in the scaffold view.']]);
  /* From the far end of a crossing the reader first returns to E01. */
  const far = follow(data, start, 'analytify').nav;
  assert.match(compareAt(data, far, 'inclusions').problem, /starts at E01/);
  const both = decodeNav(data, encodeNav(far) + '&compare=inclusions');
  assert.deepEqual([both.nav.crossing, both.nav.compare], ['analytify', null]);
  assert.match(both.problems.join(), /names a crossing and a comparison/);
  assert.deepEqual([origin(open).focus, origin(open).compare], ['E01', null]);
});
