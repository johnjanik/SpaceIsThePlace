/* VI06 exit tests: E in the Langlands chart. Identity isolation, two ordered
   routes, one empty position, good Euler factors and no inverse. No DOM. */
import { strict as assert } from 'node:assert';
import test from 'node:test';
import {
  HOME, circuit, circuitSet, circuitsAt, claimClosure, compareAt, comparisonStops, crossing, crossingsAt, decodeNav, encodeNav, eulerFactor, follow,
  gaussianCoefficient, observeAll, origin, pick, pointCount, reviveNav, stepObservation, stopAt, validateEvidence, visit, type AtlasData, type ClaimView,
} from '../src/index.js';
import { changed, load, sign } from './atlas.js';

const data = load();
const at = (stop: string, d = data, filter: 'reviewed' | 'accepted' = 'reviewed') => circuit(d, 'langlands', stop, filter)!;
const STOPS = ['motive', 'etale', 'modularity', 'explicit', 'hasseweil', 'factor-3', 'factor-5', 'theorem', 'empty'];
/** What M04 has on the same arrow, put beside E's own claim. */
const m04 = (ref: string): ClaimView => ({
  subject: { type: 'chart-edge', ref, chart: 'global' }, predicate: 'realization', value: 'about M04', hypotheses: 'm04 only', source: 'test',
  mathStatus: 'established', editStatus: 'accepted', domain: { identity: 'm04' }, dependsOn: [],
});

test('circuit: four supported links, three intake records, one empty position', () => {
  const v = at('motive');
  assert.deepEqual(v.links.map((l) => [l.over, l.source, l.target, l.verdict.ok, l.witness]), [
    ['etale', 'h1E', 'E06', true, ['CLM-0078']],
    ['modularity', 'E06', 'fE', true, ['CLM-0079']],
    ['explicit', 'fE', 'LEs', true, ['CLM-0080']],
    ['hasseweil', 'h1E', 'LEs', true, ['CLM-0081']],
  ]);
  assert.deepEqual(v.paths.map((p) => [p.links, p.verdict.ok]), [[['etale', 'modularity', 'explicit'], true], [['hasseweil'], true]]);
  assert.deepEqual(v.dots.filter((d) => d.record?.status === 'intake').map((d) => d.record!.id).sort(), ['LEs', 'fE', 'h1E']);
  assert.deepEqual(v.dots.filter((d) => !d.record).map((d) => d.world), ['dyn']);
  assert.deepEqual(circuitSet(data, 'langlands')!.stops.map((s) => s.id), STOPS);
  for (const s of STOPS) assert.deepEqual(at(s).stop.path.chips.map((c) => c[0]), ['S', 'Sy', 'D', 'C', 'R'], s);
  assert.deepEqual([v.preview, v.accepted], [true, 0]);
  assert.equal(circuit(data, 'langlands', 'nowhere'), null);
  assert.equal(circuit(data, 'twist', 'j'), null);
});

test('circuit: support for M04 never stands in for E', () => {
  for (const [over, own] of [['etale', 'CLM-0078'], ['modularity', 'CLM-0079'], ['explicit', 'CLM-0080'], ['hasseweil', 'CLM-0081']] as const) {
    const refs = data.charts.get('global')!.edges.find((e) => e.id === over)!.support!.refs!;
    assert.equal(refs.length, 2, 'the arrow keeps both claims');
    const d = changed((x) => {
      delete x.evidence!.claims[own];
      x.evidence!.claims[refs.find((r) => r !== own)!] = m04(over);
    });
    const v = at(over, d);
    assert.deepEqual([v.verdict.ok, v.verdict.reason], [false, `${own} is missing`]);
    /* 0081 rests on 0079 and 0080, so losing either also closes the direct route. Nothing else falls. */
    assert.deepEqual(v.links.filter((l) => !l.verdict.ok).map((l) => l.over), over === 'modularity' || over === 'explicit' ? [over, 'hasseweil'] : [over]);
    assert.equal(at('theorem', d).verdict.ok, false, 'the theorem needs both routes');
  }
  const swapped = changed((x) => {
    x.evidence!.claims['CLM-0115'] = m04('etale');
    circuitSet(x, 'langlands')!.links[0].witness = ['CLM-0115'];
  });
  assert.deepEqual(validateEvidence(swapped), ['langlands/etale: CLM-0115 is about m04']);
  assert.match(at('etale', swapped).verdict.reason, /CLM-0115 is not about h1e/);
  const all = claimClosure(data.evidence!, STOPS.flatMap((s) => at(s).claims));
  assert.ok(all.every((c) => (data.evidence!.claims[c].domain?.identity ?? 'h1e') === 'h1e'), 'no prerequisite belongs to M04');
});

test('circuit: a blocked premise closes exactly what rests on it', () => {
  const block = (id: string) => changed((x) => Object.assign(x.evidence!.claims[id], { editStatus: 'blocked', reason: 'recount' }));
  const off = (d: AtlasData) => at('motive', d).links.filter((l) => !l.verdict.ok).map((l) => l.over);
  assert.deepEqual(off(block('CLM-0069')), ['etale', 'modularity', 'hasseweil']);
  for (const c of ['CLM-0328', 'CLM-0329', 'CLM-0331']) assert.deepEqual(off(block(c)), [], 'no link rests on the continuation or on a worked example');
  assert.deepEqual(off(block('CLM-0073')), ['modularity', 'explicit', 'hasseweil']);
  assert.deepEqual(off(block('CLM-0302')), [], 'the converse theorem supports nothing here');
  assert.deepEqual(at('motive', data, 'accepted').links.filter((l) => l.verdict.ok), []);
  assert.match(at('theorem', data, 'accepted').verdict.reason, /not accepted yet/);
  const one = at('factor-5', block('CLM-0323'));
  assert.deepEqual([one.factors.map((f) => f.verdict.ok), one.verdict.ok], [[true, false], false]);
});

test('circuit: the empty position stays empty', () => {
  const v = at('empty');
  assert.deepEqual([v.verdict.ok, v.stop.claims, v.lit], [false, [], []]);
  assert.deepEqual(v.set.empty.elsewhere.map((e) => [e.over, e.claims, e.identities, e.blocked]), [['flow', 13, ['m04'], false], ['gestalt', 1, [], true]]);
  assert.ok(v.stop.path.chips.every((c) => c[1] === 'lost'));
  assert.ok(!v.links.some((l) => l.from === 'dyn' || l.to === 'dyn'));
  const filled = changed((x) => { x.charts.get('global')!.identities.h1e.dots.dyn = { ref: 'A10' }; });
  assert.deepEqual(validateEvidence(filled), ['langlands: dyn is not empty']);
});

test('circuit: walking back is navigation and builds nothing', () => {
  const set = circuitSet(data, 'langlands')!;
  let nav = compareAt(data, pick(data, { ...HOME, view: 'route' }, 'E01'), 'langlands', 'empty').nav;
  const seen = [nav.observe];
  for (let i = 0; i < 12; i++) seen.push((nav = stepObservation(data, nav, -1)).observe);
  assert.deepEqual([...new Set(seen)].reverse(), STOPS);
  assert.deepEqual(at(seen.at(-1)!), at('motive'), 'the way through a stop does not change what it says');
  const turned = changed((x) => { const l = circuitSet(x, 'langlands')!.links[3]; [l.from, l.to] = [l.to, l.from]; });
  assert.deepEqual(validateEvidence(turned), ['langlands/hasseweil: runs against its arrow']);
  const back = changed((x) => { circuitSet(x, 'langlands')!.links[3].over = 'converse'; });
  assert.ok(validateEvidence(back).includes('langlands: links differ from those of h1e'));
  for (const s of ['explicit', 'theorem']) {
    const stop = set.stops.find((q) => q.id === s)!;
    assert.match(stop.path.back, /converse theorem/i);
    assert.ok(!stop.claims.includes('CLM-0302'), 'the converse is mentioned, never relied on');
  }
  assert.ok(['h1E', 'fE', 'LEs'].every((r) => crossingsAt(data, r).length === 0), 'no crossing starts or ends at the new positions');
});

/** Points over the field with p² elements, written F_p[t]/(t² − 2). 2 is not a square modulo 3 or 5. */
function pointsOverSquare(a: number, p: number): number {
  type F = [number, number];
  const m = (n: number) => ((n % p) + p) % p;
  const mul = ([x, y]: F, [u, v]: F): F => [m(x * u + 2 * y * v), m(x * v + y * u)];
  const all: F[] = Array.from({ length: p * p }, (_, i) => [i % p, Math.floor(i / p)]);
  const squares = all.map((y) => mul(y, y).join());
  return 1 + all.reduce((n, x) => {
    const c = mul(mul(x, x), x);
    return n + squares.filter((s) => s === [m(c[0] + a * x[0]), m(c[1] + a * x[1])].join()).length;
  }, 0);
}

test('circuit: good Euler factors at 3 and 5, and what must be declined', () => {
  const texts = (s: string) => at(s).factors.map((f) => f.factor.text);
  assert.deepEqual(texts('factor-3'), ['1 + 3T²', '1 + 3T²']);
  assert.deepEqual(texts('factor-5'), ['1 + 2T + 5T²', '1 − 2T + 5T²']);
  assert.deepEqual(at('factor-5').factors.map((f) => f.factor.arithmetic), ['1 + 2T/5 + T²/5', '1 − 2T/5 + T²/5']);
  /* The whole polynomial predicts the count over the quadratic extension: p² + 1 − (a² − 2p). */
  for (const p of [3, 5]) for (const a of [-1, -4]) {
    const f = eulerFactor({ a, b: 0 }, p, p === 3 ? 5 : 3);
    assert.ok('trace' in f);
    assert.equal(pointsOverSquare(a, p), p * p + 1 - (f.trace ** 2 - 2 * p));
  }
  const why = (p: number, l: number) => { const f = eulerFactor({ a: -1, b: 0 }, p, l); return 'declined' in f ? f.declined : ''; };
  assert.match(why(5, 5), /ramified at 5/);
  assert.match(why(2, 3), /singular modulo 2/);
  assert.match(why(4, 3), /must be primes/);
  assert.deepEqual(eulerFactor({ a: -1, b: 0 }, 5, 3), eulerFactor({ a: -1, b: 0 }, 5, 7), 'another ℓ gives the same factor');
  const d = changed((x) => { circuitSet(x, 'langlands')!.stops[6].factors![1].trace = -2; });
  assert.deepEqual(validateEvidence(d), ['langlands/factor-5: the two calculations disagree']);
});

test('circuit: the newforms of the two curves, found without counting', () => {
  const v = at('factor-5');
  assert.deepEqual(v.newforms.map((f) => [f.example.equation, f.newform.level, f.newform.text]), [['y² = x³ − x', 32, 'η(4z)²η(8z)²'], ['y² = x³ − 4x', 64, 'η(8z)⁸/(η(4z)²η(16z)²)']]);
  assert.deepEqual(['factor-3', 'factor-5'].map((s) => at(s).factors.map((f) => [f.factor.trace, f.factor.coefficient])), [[[0, 0], [0, 0]], [[-2, -2], [2, 2]]]);
  assert.deepEqual(STOPS.filter((s) => at(s).newforms.length), ['modularity', 'factor-3', 'factor-5']);
  /* Far past the coefficients the claims state. */
  for (let p = 3; p < 200; p += 2) {
    if (Array.from({ length: p - 2 }, (_, i) => i + 2).some((d) => p % d === 0)) continue;
    assert.equal(pointCount({ a: -1, b: 0 }, p)!.trace, gaussianCoefficient(p, null), `E at ${p}`);
    assert.equal(pointCount({ a: -4, b: 0 }, p)!.trace, gaussianCoefficient(p, 2), `E′ at ${p}`);
  }
  for (const s of [null, 2] as const) {
    const a = (n: number) => gaussianCoefficient(n, s);
    assert.deepEqual([a(1), a(2), a(4), a(65), a(25)], [1, 0, 0, a(5) * a(13), a(5) ** 2 - 5], 'the recurrences of a newform whose level is even');
  }
  const block = (id: string) => changed((x) => Object.assign(x.evidence!.claims[id], { editStatus: 'blocked', reason: 'recount' }));
  for (const c of ['CLM-0331', 'CLM-0329']) {
    const w = at('factor-5', block(c));
    assert.deepEqual([w.factors.map((f) => f.verdict.ok), w.factors.map((f) => f.form.ok), w.verdict.ok], [[true, true], [false, true], true], 'the count stands without the newform');
  }
  const wrong = changed((x) => { circuitSet(x, 'langlands')!.newforms[1].coefficients[4] = -2; });
  assert.deepEqual(validateEvidence(wrong), ['langlands/Et: the two calculations of the newform disagree']);
  const crossed = changed((x) => { circuitSet(x, 'langlands')!.newforms[1].symbol = null; });
  assert.ok(validateEvidence(crossed).includes('langlands/factor-5: the count and the newform differ for Et'));
});

test('circuit: the continuation is a consequence of the theorem and supports no link', () => {
  const c = data.evidence!.claims;
  assert.deepEqual([c['CLM-0328'].subject.ref, c['CLM-0328'].dependsOn], ['LEs', ['CLM-0074', 'CLM-0081']]);
  assert.ok(c['CLM-0081'].dependsOn!.includes('CLM-0079'));
  assert.deepEqual(['explicit', 'theorem'].map((s) => at(s).stop.cites!.includes('CLM-0328') && !at(s).stop.claims.includes('CLM-0328')), [true, true]);
  assert.ok(['CLM-0079', 'CLM-0080', 'CLM-0081', 'CLM-0328'].every((i) => /Diamond–Shurman/.test(c[i].source)));
});

test('circuit state: entered by binding, left to where the reader was', () => {
  assert.deepEqual(['E01', 'E02', 'E06', 'h1E', 'fE', 'LEs', 'M04'].map((r) => circuitsAt(data, r).length), [1, 0, 1, 1, 1, 1, 0]);
  const set = circuitSet(data, 'langlands')!;
  assert.deepEqual(['mot', 'gal', 'auto', 'lfun', 'dyn'].map((w) => stopAt(set, w)), ['motive', 'etale', 'modularity', 'theorem', 'empty']);
  const start = pick(data, HOME, 'E01');
  const open = compareAt(data, start, 'langlands').nav;
  assert.deepEqual([open.view, open.anchor, open.focus, open.observe], ['worlds', 'E01', 'E01', 'motive']);
  assert.match(compareAt(data, pick(data, HOME, 'M04'), 'langlands').problem, /starts at E01/);
  assert.match(compareAt(data, pick(data, HOME, 'E06'), 'twist').problem, /starts at E01/);
  /* From the realization E06, with its crossing still open. */
  const real = follow(data, start, 'ladic').nav;
  const from = compareAt(data, real, 'langlands', 'etale').nav;
  assert.deepEqual([from.anchor, from.focus, from.crossing], ['E01', 'E06', null]);
  assert.deepEqual([origin(from).view, origin(from).focus, origin(open).focus], ['scaffold', 'E06', 'E01']);
  assert.deepEqual([visit(data, from, 'scaffold').focus, visit(data, from, 'route').focus], ['E01', 'E06']);
  for (const n of [open, from, visit(data, from, 'route'), compareAt(data, start, 'langlands', 'factor-5').nav]) {
    assert.deepEqual(decodeNav(data, encodeNav(n)), { nav: n, problems: [] });
    assert.deepEqual(reviveNav(data, n), { nav: n, problems: [] });
  }
  assert.equal(encodeNav(from), 'anchor=E01&focus=E06&compare=langlands&observe=etale');
  /* The trace seen in the twist comparison leads to the same prime here, and the prime route is untouched. */
  const seen = compareAt(data, start, 'twist', 'trace-5').nav;
  assert.equal(compareAt(data, seen, 'langlands', 'factor-5').nav.observe, 'factor-5');
  assert.deepEqual(comparisonStops(data, 'langlands')!.stops, STOPS);
  assert.equal(data.route.id, 'prime-to-adele');
  assert.match(decodeNav(data, 'anchor=E01&compare=langlands&observe=flow').problems.join(), /no observation flow/);
});

test('release: once the claims of the demonstrations are accepted, the stricter filter changes no verdict', () => {
  const d = sign(load());
  const same = <T>(read: (filter: 'reviewed' | 'accepted') => T, name: string) => assert.deepEqual(read('accepted'), read('reviewed'), name);
  for (const id of Object.keys(d.evidence!.applications)) same((f) => crossing(d, id, f)!.steps.map((s) => s.verdict), id);
  same((f) => observeAll(d, 'twist', f).map((o) => [o.same, o.groups]), 'twist');
  for (const s of STOPS) same((f) => [at(s, d, f).verdict, at(s, d, f).links.map((l) => l.verdict), at(s, d, f).factors.map((x) => x.verdict)], s);
  assert.ok(at('motive', d, 'accepted').links.every((l) => l.verdict.ok));
  assert.ok(observeAll(d, 'twist', 'accepted').some((o) => o.same !== null));
});
