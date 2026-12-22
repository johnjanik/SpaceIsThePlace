/* VI00 exit tests: the evidence projection and the shared navigation state.
   No graphics context, no DOM. */
import { strict as assert } from 'node:assert';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';
import {
  HOME,
  claimClosure,
  claimVerdict,
  crossing,
  crossingsAt,
  decodeNav,
  dimensionReading,
  encodeNav,
  explainMove,
  follow,
  origin,
  pick,
  readingsOf,
  scaffold,
  validateEvidence,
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
  for (const m of ev.measurements.filter((x) => x.claim))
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
  assert.deepEqual(crossingsAt(data, 'E01').map((o) => [o.reading, o.target]), [['construction', 'E02']]);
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
