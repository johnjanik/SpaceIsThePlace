/* VI00 exit tests: the evidence projection and the shared navigation state.
   No graphics context, no DOM. */
import { strict as assert } from 'node:assert';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';
import {
  HOME,
  claimClosure,
  choicesAt,
  claimVerdict,
  coefficientsOf,
  compareAt,
  crossing,
  crossingsAt,
  decodeNav,
  dimensionReading,
  dimensionTable,
  encodeNav,
  reviveNav,
  explainMove,
  follow,
  hold,
  observe,
  observeAll,
  origin,
  pick,
  pointCount,
  principleAnswers,
  readingsOf,
  scaffold,
  scaling,
  stepObservation,
  validateEvidence,
  visit,
  type AtlasData,
  type NavState,
} from '../src/index.js';
import { loadAtlasFromDir } from '../src/node.js';

const here = dirname(fileURLToPath(import.meta.url));
const load = (): AtlasData => loadAtlasFromDir(resolve(here, '../../../../data'));
const data = load();
const ev = data.evidence!;
const changed = (f: (d: AtlasData) => void): AtlasData => {
  const d = load();
  f(d);
  return d;
};

test('projection: the live file is structurally sound', () => {
  assert.deepEqual(validateEvidence(data), []);
  /* LN-D04 belongs to a map, so no record stores it. */
  for (const m of ev.measurements.filter((x) => x.claim && x.lane !== 'LN-D04'))
    assert.equal(data.records.get(m.subject)!.measurements![m.lane], m.value, `${m.subject} ${m.lane}`);
});

test('crossing: E01 to E02 is two typed steps through a local algebraic curve', () => {
  const x = crossing(data, 'analytify')!;
  assert.deepEqual([x.from, x.to, x.preview, x.verdict.ok, x.accepted], ['E01', 'E02', true, true, 0]);
  assert.deepEqual(x.steps.map((s) => s.type), ['ET09.base-change', 'ET03.apply-functor']);
  assert.equal(x.steps[0].output.label, 'E_ℂ');
  assert.equal(x.steps[0].output.local, true);
  assert.equal(data.records.has('EC'), false, 'the intermediate has no record');
  assert.deepEqual(x.answers.map((a) => a.kind), ['kept', 'changed', 'lost', 'back']);
  assert.ok(x.answers.every((a) => a.items.every((i) => i.verdict.ok && (i.claims.length || i.source))));
});

test('floors: E02 reads 1 complex and 2 real, E01 parks with its own reason', () => {
  const at = (id: string, lane: string) => dimensionReading(data, id, lane);
  assert.deepEqual([at('E01', 'krull').value, at('E01', 'kinddef').value], [1, 1]);
  assert.deepEqual([at('E02', 'complex').value, at('E02', 'real').value, at('E02', 'kinddef').value], [1, 2, 2]);
  assert.equal(at('E02', 'kinddef').lane, 'LN-D01');
  for (const lane of ['complex', 'real', 'krull'] as const)
    assert.equal(scaffold(data, lane).placed.find((p) => p.id === 'E02')?.value, at('E02', lane).value, `scaffold agrees in ${lane}`);
  for (const lane of ['complex', 'real']) {
    const p = at('E01', lane);
    assert.equal(p.value, undefined);
    assert.equal(p.park!.state, 'na');
    assert.match(p.park!.reason, /E02/);
  }
  assert.equal(at('E02', 'krull').park!.state, 'na');
  assert.equal(at('E01', 'haus').park!.state, 'unreviewed');
  assert.equal(at('A05', 'real').park!.state, 'undefined');
  assert.deepEqual(readingsOf(data, 'E02').map((r) => [r.uiLane, r.value]), [['real', 2], ['complex', 1]]);
});

test('floors: a genuine zero is a value, and a coefficient rank is not a floor', () => {
  assert.equal(dimensionReading(data, 'M01', 'krull').value, 0);
  assert.equal(ev.claims['CLM-0063'].subject.lane, undefined);
  assert.ok(!ev.measurements.some((m) => m.claim === 'CLM-0063' || m.claim === 'CLM-0087'));
});

test('labels carry no identity: renaming changes text, not results', () => {
  const d = changed((x) => {
    x.records.get('E01')!.name = 'renamed';
    x.records.get('E02')!.label = 'T';
    x.evidence!.applications.analytify.label = 'Something else';
    x.lanes.find((l) => l.id === 'complex')!.name = 'renamed lane';
  });
  assert.deepEqual(validateEvidence(d), []);
  assert.equal(crossing(d, 'analytify')!.verdict.ok, true);
  assert.equal(dimensionReading(d, 'E02', 'complex').value, 1);
  assert.equal(follow(d, pick(d, HOME, 'E01'), 'analytify').nav.focus, 'E02');
});

test('witnesses: removal disables the dependents and nothing else', () => {
  const without = (id: string) => changed((d) => delete d.evidence!.claims[id]);
  const real = without('CLM-0062');
  assert.equal(dimensionReading(real, 'E02', 'real').verdict.ok, false);
  assert.equal(dimensionReading(real, 'E02', 'complex').verdict.ok, true);
  assert.equal(dimensionReading(real, 'E01', 'krull').verdict.ok, true);
  assert.equal(crossing(real, 'analytify')!.verdict.ok, false, 'CLM-0076 rests on CLM-0062');
  const cx = without('CLM-0061');
  assert.equal(dimensionReading(cx, 'E02', 'real').verdict.ok, false, 'CLM-0062 rests on CLM-0061');
  const rank = without('CLM-0063');
  assert.equal(crossing(rank, 'analytify')!.verdict.ok, true, 'the Betti rank supports nothing here');
});

test('blocked premises: explain, never license', () => {
  const d = changed((x) => {
    const c = x.evidence!.claims['CLM-0054'];
    c.editStatus = 'blocked';
    c.reason = 'test block';
  });
  const v = claimVerdict(d.evidence!, 'CLM-0076');
  assert.equal(v.ok, false);
  assert.match(v.reason, /CLM-0054 is blocked: test block/);
  const x = crossing(d, 'analytify')!;
  assert.match(x.steps[1].verdict.reason, /blocked/);
  assert.equal(follow(d, pick(d, HOME, 'E01'), 'analytify').nav.focus, 'E01', 'an unavailable crossing cannot be followed');
});

test('accepted-only: legitimately empty today, and open once people accept', () => {
  assert.equal(crossing(data, 'analytify', 'accepted')!.verdict.ok, false);
  const d = changed((x) => Object.values(x.evidence!.claims).forEach((c) => (c.editStatus = 'accepted')));
  assert.equal(crossing(d, 'analytify', 'accepted')!.verdict.ok, true);
});

test('roles: named order is free, tuple order is not', () => {
  const free = changed((d) => {
    const s = d.evidence!.applications.analytify.steps[0];
    d.evidence!.applications.analytify.steps[0] = Object.fromEntries(Object.entries(s).reverse()) as unknown as typeof s;
  });
  assert.deepEqual(validateEvidence(free), []);
  const swapped = changed((d) => (d.evidence!.applications.analytify.steps[0].roles.change as string[]).reverse());
  assert.ok(validateEvidence(swapped).some((m) => m.includes('needs a pointed-curve')));
  const skip = changed((d) => (d.evidence!.applications.analytify.steps[1].roles.analytic = 'E01'));
  assert.ok(validateEvidence(skip).some((m) => m.includes('over ℂ')));
  const early = changed((d) => d.evidence!.applications.analytify.steps.reverse());
  assert.ok(validateEvidence(early).some((m) => m.includes('before it is constructed')));
});

test('backwards: E02 offers navigation only, never an inverse construction', () => {
  assert.deepEqual(crossingsAt(data, 'E01').map((o) => [o.reading, o.target]), ['E02', 'E03', 'E05', 'E06'].map((t) => ['construction', t]));
  for (const id of ['E03', 'E05', 'E06']) assert.deepEqual(crossingsAt(data, id).map((o) => [o.reading, o.target]), [['navigation', 'E01']]);
  assert.deepEqual(crossingsAt(data, 'E02').map((o) => [o.reading, o.target]), [['navigation', 'E01']]);
  const r = follow(data, pick(data, HOME, 'E02'), 'analytify');
  assert.equal(r.nav.crossing, null);
  assert.match(r.problem, /starts at E01/);
  assert.ok(Object.values(ev.applications).every((a) => a.steps.every((s) => s.out !== 'E01')));
});

test('walk: anchor stays, focus moves, the lens is free, return is exact', () => {
  const start = pick(data, { ...HOME, lane: 'krull' }, 'E01');
  const there = follow(data, start, 'analytify').nav;
  assert.deepEqual([there.anchor, there.focus, there.crossing, there.lane], ['E01', 'E02', 'analytify', 'krull']);
  const lens: NavState = { ...there, lane: 'complex' };
  assert.equal(pick(data, lens, 'E01').crossing, 'analytify', 'looking back at the start keeps the crossing open');
  assert.equal(pick(data, lens, 'floor:1').anchor, 'E01');
  assert.deepEqual(pick(data, lens, 'C01'), { ...lens, anchor: 'C01', focus: 'C01', crossing: null });
  assert.deepEqual(origin(lens), { ...HOME, anchor: 'E01', focus: 'E01' });
});

test('explanations: a lens change moves one object, a crossing compares two', () => {
  const r = (id: string, lane: string) => dimensionReading(data, id, lane);
  assert.match(explainMove(r('E02', 'real'), r('E02', 'complex')), /E02 moved from floor 2 to floor 1 .*The object is the same\./);
  assert.match(explainMove(r('E01', 'krull'), r('E02', 'real')), /two different objects/);
  assert.match(explainMove(r('E01', 'krull'), r('E01', 'complex')), /E01 left the floors: E01 is a scheme/);
});

test('links: round trip, and bad ones say why and land somewhere safe', () => {
  const walk: NavState = { ...HOME, lane: 'complex', anchor: 'E01', focus: 'E02', crossing: 'analytify' };
  assert.deepEqual(decodeNav(data, '#' + encodeNav(walk)), { nav: walk, problems: [] });
  assert.equal(encodeNav(HOME), '');
  const cases: [string, RegExp, string | null][] = [
    ['anchor=E99', /no record E99/, null],
    ['anchor=E01&lane=imaginary', /no dimension lane called imaginary/, 'E01'],
    ['anchor=E01&focus=E02&crossing=teleport', /no crossing teleport/, 'E01'],
    ['anchor=E02&focus=E01&crossing=analytify', /runs from E01 to E02/, 'E02'],
    ['anchor=E01&focus=E02&crossing=analytify&filter=accepted', /not accepted yet/, 'E01'],
    ['anchor=%E0%A4%A', /unreadable anchor/, null],
  ];
  for (const [text, why, focus] of cases) {
    const { nav, problems } = decodeNav(data, text);
    assert.match(problems.join(' '), why, text);
    assert.equal(nav.focus, focus, text);
    assert.equal(nav.crossing, null, text);
  }
});

test('builds without the projection keep every older query', () => {
  const d = changed((x) => delete x.evidence);
  assert.deepEqual(crossingsAt(d, 'E01'), []);
  assert.equal(crossing(d, 'analytify'), null);
  assert.equal(dimensionReading(d, 'E02', 'complex').value, 1);
  assert.equal(scaffold(d, 'kinddef').placed.length, 21);
  assert.equal(validateEvidence(d).length, 1);
  assert.deepEqual(claimClosure(ev, ['CLM-0076']).sort(), ['CLM-0054', 'CLM-0056', 'CLM-0060', 'CLM-0061', 'CLM-0062', 'CLM-0076']);
});

/* ---------------- VI03: the other branches ---------------- */

test('E03: a chosen model, then two steps back to the same curve and not to the choice', () => {
  const x = crossing(data, 'intmodel')!;
  assert.deepEqual(x.steps.map((s) => s.type), ['ET07.choose-model', 'ET09.generic-fiber-of', 'ET04.sameness-witness']);
  assert.deepEqual(x.steps[0].inputs.map((i) => i.label), ['E01'], 'the model is the output of the choice, not an input');
  assert.deepEqual(x.arcs.map((a) => [a.from, a.via, a.to]), [['E01', null, 'E03'], ['E03', 'generic fiber', 'E01']]);
  assert.match(x.answers[3].items[0].text, /forget which model/);
  assert.equal(x.split!.parts.reduce((n, p) => n + p.value, 0), dimensionReading(data, 'E03', 'krull').value);
  assert.equal(dimensionReading(data, 'E03', 'krull').base, 'ℤ');
});

test('E05 and E06: different field, structure and action, and no floor in any lens', () => {
  const [dr, et] = [coefficientsOf(data, 'E05')!, coefficientsOf(data, 'E06')!];
  assert.deepEqual([dr.value, et.value], [2, 2], 'the number alone cannot tell them apart');
  assert.deepEqual([dr.field, et.field], ['ℚ', 'ℚℓ']);
  assert.deepEqual([dr.cells.length, et.cells.length], [2, 0]);
  assert.deepEqual([dr.action, !!et.action], [null, true]);
  for (const id of ['derham', 'ladic']) {
    const x = crossing(data, id)!;
    assert.equal(x.edge, null, 'no live relation is claimed');
    assert.equal(x.steps[x.steps.length - 1].variance, 'contravariant');
  }
  for (const id of ['E05', 'E06'])
    for (const l of data.lanes) {
      const r = dimensionReading(data, id, l.id);
      assert.equal(r.value, undefined);
      assert.match(r.park!.reason, /counts coefficients/);
      assert.ok(!scaffold(data, l.id).placed.some((p) => p.id === id));
    }
  assert.match(explainMove(dimensionReading(data, 'E05', 'real'), dimensionReading(data, 'E05', 'complex')), /no floor in this lens either/);
});

test('choices: each one takes away exactly what needs it', () => {
  const ok = (without: string[]) => crossingsAt(data, 'E01', 'reviewed', without).filter((o) => o.verdict.ok).map((o) => o.target);
  assert.deepEqual(ok([]), ['E02', 'E03', 'E05', 'E06']);
  assert.deepEqual(ok(['model']), ['E02', 'E05', 'E06'], 'analytification needs no integral model');
  assert.deepEqual(ok(['embedding']), ['E03', 'E05', 'E06'], 'de Rham cohomology itself needs no embedding');
  const betti = (without: string[]) => crossing(data, 'derham', 'reviewed', without)!.comparisons[0].removed;
  assert.equal(betti([]), '');
  assert.equal(betti(['embedding']), 'ℚ ⊂ ℂ', 'its comparison with Betti does');
  assert.equal(betti(['model']), '');
  assert.deepEqual(choicesAt(data, 'E01').map((c) => [c.id, c.usedBy]), [['embedding', ['Analytification', 'De Rham cohomology']], ['model', ['Integral model']]]);
  const nav = hold(pick(data, HOME, 'E01'), 'embedding', false);
  assert.match(follow(data, nav, 'analytify').problem, /a choice you set aside: ℚ ⊂ ℂ/);
  assert.deepEqual(hold(nav, 'embedding', true), pick(data, HOME, 'E01'));
});

/* ---------------- VI04: every number near E01 ---------------- */

test('table: floors are floors, ranks are not, and a zero is a value', () => {
  const t = dimensionTable(data, 'E04')!;
  assert.deepEqual(t.rows.filter((r) => r.floor).map((r) => [r.subject, r.lane, r.value]), [['E01', 'LN-D03', 1], ['E02', 'LN-D02', 1], ['E02', 'LN-D01', 2], ['E03', 'LN-D03', 2], ['E04', 'LN-D05', 1]]);
  for (const r of t.rows.filter((x) => x.floor)) {
    const lane = data.lanes.find((l) => l.ln === r.lane);
    if (lane) assert.equal(scaffold(data, lane.id).placed.find((p) => p.id === r.subject)!.value, r.value);
  }
  const by = (claim: string) => t.rows.find((r) => r.claim === claim)!;
  assert.equal(by('CLM-0065').lane, 'LN-D04');
  assert.equal(by('CLM-0055').value, 0);
  assert.equal(by('CLM-0082').value, 2, 'a group of dimension 0 with two elements');
  assert.notEqual(by('CLM-0055').unit, by('CLM-0082').unit);
  assert.ok(t.rows.every((r) => r.verdict.ok && r.unit && r.base));
  assert.equal(new Set(t.rows.map((r) => [r.subject, r.measures, r.unit, r.base].join())).size, t.rows.length);
});

test('parks: all four states keep their own reason', () => {
  const d = changed((x) => x.evidence!.measurements.push({ subject: 'E04', lane: 'LN-D01', state: 'infinite', reason: 'test: infinite here' }));
  const at = (id: string, lane: string) => dimensionReading(d, id, lane).park!;
  assert.deepEqual([at('A05', 'real').state, at('E03', 'complex').state, at('E04', 'real').state, at('E01', 'haus').state], ['undefined', 'na', 'infinite', 'unreviewed']);
  assert.equal(new Set([at('A05', 'real'), at('E03', 'complex'), at('E04', 'real'), at('E01', 'haus')].map((p) => p.reason)).size, 4);
});

test('wheel: a principle selects claims and changes none', () => {
  const before = JSON.stringify(ev.claims);
  const ask = (p: string) => principleAnswers(data, 'E02', p).map((a) => a.claim);
  assert.deepEqual(ask('D'), ['CLM-0061', 'CLM-0062', 'CLM-0063']);
  assert.deepEqual(ask('R'), ['CLM-0076']);
  assert.equal(principleAnswers(data, 'E01', 'R')[1].verdict.ok, false, 'CLM-0059 stays blocked and visible');
  assert.deepEqual(principleAnswers(data, 'C01', 'D'), []);
  assert.equal(JSON.stringify(ev.claims), before);
});

/* ---------------- VI05: two curves, one observation ---------------- */

const twist = (id: string, swapped = false) => observe(data, 'twist', id, 'reviewed', swapped)!;

test('twist: which observations separate the curves', () => {
  const same = Object.fromEntries(['q-iso', 'j', 'sqrt2', 'trace-3', 'trace-5', 'trace-2'].map((id) => [id, twist(id).same]));
  assert.deepEqual(same, { 'q-iso': false, j: true, sqrt2: true, 'trace-3': true, 'trace-5': false, 'trace-2': null });
  assert.deepEqual(twist('trace-5').rows.map((r) => [r.output.counts, r.formula]), [
    [[1, 1, 2, 2, 1], 'a₅ = 5 + 1 − 8 = −2'],
    [[1, 0, 1, 1, 0], 'a₅ = 5 + 1 − 4 = 2'],
  ]);
  assert.deepEqual(twist('trace-3').rows.map((r) => r.output.text), ['4 points, trace 0', '4 points, trace 0']);
  assert.equal(twist('sqrt2').rows[0].output.text, '≅ by u = √2');
  for (const o of twist('j').set.observations) assert.equal(o.notion, o.recipe === 'isomorphism' ? 'SN02' : 'SN12');
});

test('twist: swapping the curves changes no conclusion, and sources never merge', () => {
  for (const o of twist('j').set.observations) {
    const [a, b] = [twist(o.id), twist(o.id, true)];
    assert.equal(a.same, b.same, o.id);
    assert.deepEqual(a.groups.map((g) => [...g.members].sort()).sort(), b.groups.map((g) => [...g.members].sort()).sort(), o.id);
    assert.deepEqual(a.rows.map((r) => r.example.id), ['E', 'Et']);
    assert.deepEqual(b.rows.map((r) => r.example.id), ['Et', 'E']);
  }
  assert.equal(scaling(-4, -1, 2), '√2/2');
});

test('twist: an absent value joins no group, whatever the reason', () => {
  assert.deepEqual(twist('trace-2').groups, []);
  assert.equal(pointCount({ a: -1, b: 0 }, 2), null);
  const d = changed((x) => Object.assign(x.evidence!.claims['CLM-0086'], { editStatus: 'blocked', reason: 'test block' }));
  const blocked = observe(d, 'twist', 'trace-3')!;
  assert.deepEqual([blocked.same, blocked.groups, blocked.verdict.ok], [null, [], false]);
  assert.match(blocked.verdict.reason, /test block/);
  /* One blocked result hides that curve's value and leaves the other. */
  const half = observe(changed((x) => Object.assign(x.evidence!.claims['CLM-0322'], { editStatus: 'blocked', reason: 'recount' })), 'twist', 'trace-3')!;
  assert.deepEqual(half.rows.map((r) => r.output.text), ['4 points, trace 0', 'unavailable']);
  assert.deepEqual([half.same, half.groups.map((g) => g.members), half.verdict.ok], [null, [['E']], false]);
  assert.match(half.verdict.reason, /recount/);
  assert.equal(observe(data, 'twist', 'q-iso', 'accepted')!.same, null);
  assert.equal(observe(data, 'twist', 'nothing'), null);
});

test('twist: every value has its own proposed claim about its own equation', () => {
  for (const o of observeAll(data, 'twist')) {
    for (const r of o.rows) {
      const c = data.evidence!.claims[r.output.claim!];
      assert.deepEqual(c.subject, { type: 'record', ref: 'E01' });
      assert.ok(String(c.domain!.example ?? c.domain!.pair).includes(r.example.equation), o.observation.id);
      assert.deepEqual([c.mathStatus, c.editStatus, c.reviewer], ['established', 'reviewer-ready', undefined]);
      if (o.observation.notion === 'SN12') assert.equal(c.value, r.output.key ?? 'singular');
    }
    assert.deepEqual(observe(data, 'twist', o.observation.id, 'reviewed', true)!.rows.map((r) => r.output.claim).reverse(), o.rows.map((r) => r.output.claim));
  }
  const loose = changed((x) => {
    const c = x.evidence!.comparisons.twist;
    if (c.kind === 'observation') delete c.observations[0].outputs[1].claim;
  });
  assert.deepEqual(validateEvidence(loose), ['twist/q-iso: a value has no claim']);
});

test('twist: a tampered output is caught by the second calculation', () => {
  const d = changed((x) => {
    const c = x.evidence!.comparisons.twist;
    if (c.kind === 'observation') c.observations[4].outputs[1].key = '-2';
  });
  assert.deepEqual(validateEvidence(d), ['twist/trace-5: the two calculations disagree']);
});

test('twist as a path: Worlds and Route share one state, and a path has two ends', () => {
  const at = (id: string, from = HOME) => compareAt(data, pick(data, from, 'E01'), 'twist', id).nav;
  const route = visit(at('trace-3'), 'route');
  assert.deepEqual([route.view, route.compare, route.observe], ['route', 'twist', 'trace-3']);
  assert.deepEqual(visit(route, 'worlds'), at('trace-3'));
  assert.equal(at('j', { ...HOME, view: 'route' }).view, 'route', 'a reader in Route stays there');
  assert.equal(at('j', { ...HOME, view: 'wheel' }).view, 'worlds');
  assert.equal(stepObservation(data, visit(at('trace-2'), 'route'), 1).observe, 'trace-2');
  assert.equal(stepObservation(data, visit(at('q-iso'), 'route'), -1).observe, 'q-iso');
  assert.equal(encodeNav(route), 'view=route&anchor=E01&compare=twist&observe=trace-3');
  assert.deepEqual(decodeNav(data, encodeNav(route)), { nav: route, problems: [] });
});

test('twist stops: one per observation, each read from the curves, with five chips', () => {
  const stops = observeAll(data, 'twist');
  assert.deepEqual(stops.map((o) => [o.observation.id, o.groups.length]), [['q-iso', 2], ['j', 1], ['sqrt2', 1], ['trace-3', 1], ['trace-5', 2], ['trace-2', 0]]);
  for (const o of stops) {
    assert.deepEqual(o, observe(data, 'twist', o.observation.id));
    assert.deepEqual(o.observation.path.chips.map((c) => c[0]), ['S', 'Sy', 'D', 'C', 'R']);
    if (o.same === null) assert.ok(o.observation.path.chips.every((c) => c[1] === 'lost'), 'nothing is kept without a value');
  }
  assert.ok(observeAll(data, 'twist', 'accepted').every((o) => o.same === null && !o.groups.length));
  assert.deepEqual(observeAll(data, 'nothing'), []);
  const short = changed((x) => {
    const c = x.evidence!.comparisons.twist;
    if (c.kind === 'observation') c.observations[1].path.chips.pop();
  });
  assert.deepEqual(validateEvidence(short), ['twist/j: a stop has one chip per principle, in order']);
});

test('comparison state: opens at E01, steps through observations, closes elsewhere', () => {
  const start = pick(data, { ...HOME, lane: 'krull' }, 'E01');
  const open = compareAt(data, start, 'twist').nav;
  assert.deepEqual([open.view, open.anchor, open.focus, open.compare, open.observe], ['worlds', 'E01', 'E01', 'twist', 'q-iso']);
  const at3 = compareAt(data, start, 'twist', 'trace-3').nav;
  assert.deepEqual(stepObservation(data, stepObservation(data, at3, 1), -1), at3, '3, 5, 3 comes back to the same state');
  assert.equal(stepObservation(data, compareAt(data, start, 'twist', 'trace-2').nav, 1).observe, 'q-iso');
  assert.match(compareAt(data, pick(data, HOME, 'E02'), 'twist').problem, /starts at E01/);
  assert.equal(visit(at3, 'wheel').compare, null);
  assert.equal(visit(at3, 'scaffold').compare, null);
  assert.equal(visit(at3, 'worlds').compare, 'twist');
  assert.equal(pick(data, at3, 'E02').compare, null);
  assert.deepEqual(decodeNav(data, encodeNav(at3)), { nav: at3, problems: [] });
  const held = hold(at3, 'model', false);
  assert.deepEqual(decodeNav(data, encodeNav(held)), { nav: held, problems: [] });
  assert.match(decodeNav(data, 'anchor=E01&compare=twist&observe=trace-7').problems.join(), /no observation trace-7/);
  assert.match(decodeNav(data, 'anchor=E01&without=luck').problems.join(), /no choice called luck/);
  assert.match(decodeNav(data, 'anchor=E01&focus=E02&crossing=analytify&without=embedding').problems.join(), /set aside/);
});

test('a place remembered by an earlier build is completed, and names that are gone are dropped', () => {
  const start = pick(data, HOME, 'E01');
  const { withheld: _w, compare: _c, observe: _o, ...first } = start; // what the first walkthrough build saved
  assert.deepEqual(reviveNav(data, first), { nav: start, problems: [] });
  assert.equal(compareAt(data, reviveNav(data, first).nav, 'twist').problem, '');
  const walk = follow(data, start, 'analytify').nav;
  const at5 = compareAt(data, start, 'twist', 'trace-5').nav;
  for (const s of [HOME, walk, hold(walk, 'embedding', false), { ...walk, filter: 'accepted' as const }, pick(data, HOME, 'floor:2'), pick(data, walk, 'floor:2'), at5, visit(at5, 'route'), hold(at5, 'model', false)])
    assert.deepEqual(reviveNav(data, s), { nav: s, problems: [] }, 'a current place comes back unchanged');
  const gone = reviveNav(data, { ...walk, crossing: 'renamed' });
  assert.deepEqual([gone.nav.focus, gone.nav.crossing], ['E01', null]);
  assert.match(gone.problems.join(), /no crossing renamed/);
  assert.match(reviveNav(data, { ...start, withheld: ['luck'] }).problems.join(), /no choice called luck/);
});
