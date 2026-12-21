/* Regression fixtures: the accepted prototypes' self-checks, rehosted on core.
   Expected values are the outputs the user accepted on 20 December 2026. */
import { strict as assert } from 'node:assert';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';
import {
  chartProfile,
  constellation,
  createFrameEngine,
  cycleP,
  frob,
  idM,
  legibility,
  logP,
  matPow,
  mul,
  parkedCount,
  purity,
  scaffold,
  transpose,
  validateAtlas,
  wheelEntries,
} from '../src/index.js';
import { loadAtlasFromDir } from '../src/node.js';

const here = dirname(fileURLToPath(import.meta.url));
const data = loadAtlasFromDir(resolve(here, '../../../../data'));
const n = data.principles.length;
const engine = createFrameEngine(n);

test('validation: clean against the 0.1.x schema with the frozen counts', () => {
  const v = validateAtlas(data);
  assert.deepEqual(v.failures, []);
  assert.equal(v.ok, true);
  assert.equal(v.counts.records, 44);
  assert.equal(v.counts.principles, 5);
  assert.equal(v.counts.charts, 10);
  assert.equal(v.counts.chartEdges, 40);
  assert.equal(v.counts.routeSteps, 9);
  assert.equal(v.counts.wheelRecords, 10);
  assert.equal(v.counts.scaffoldPlaced, 21);
  assert.equal(v.counts.scaffoldGutter, 5);
});

test('frame: orthonormal in all modes', () => {
  for (const mode of ['logp', 'orig', 'givens'] as const)
    for (const th of [0, 0.5, 1, 2.3, 5, -1.7, -3.2]) {
      const F = engine.frameAt(mode, th);
      assert.ok(frob(mul(transpose(F), F), idM(n)) < 1e-9, `${mode} theta ${th}`);
    }
});

test('frame: log P detents are exact cyclic permutations', () => {
  const P = cycleP(n);
  for (let k = -3; k <= 8; k++)
    assert.ok(frob(engine.frameAt('logp', k), matPow(P, k)) < 1e-9, `detent ${k}`);
  // coefficients for n = 5, as recorded in the accepted prototypes:
  // L = a*(P - P^T) + b*(P^2 - P^3), a from entry (1,0), b from (2,0)
  const L = logP(5);
  assert.ok(Math.abs(L[1][0] - 1.0689593321155952) < 1e-9);
  assert.ok(Math.abs(L[2][0] - -0.6606531998388248) < 1e-9);
  // and the construction generalizes: SO(7) detents are exact as well
  const e7 = createFrameEngine(7);
  const P7 = cycleP(7);
  for (let k = 0; k <= 7; k++)
    assert.ok(frob(e7.frameAt('logp', k), matPow(P7, k)) < 1e-9, `n=7 detent ${k}`);
});

test('frame: the original generator never realigns (golden-ratio drift)', () => {
  // closest approach to any detent over theta in (0.5, 40], closed form, n = 5
  const SPEED = (4 * Math.PI) / 5 / (2 * Math.sin((Math.PI * 72) / 180));
  const w1 = 2 * Math.sin((Math.PI * 72) / 180) * SPEED;
  const w2 = 2 * Math.sin((Math.PI * 144) / 180) * SPEED;
  let best = Infinity;
  for (let th = 0.5; th <= 40; th += 0.001)
    for (let m = 0; m < 5; m++) {
      const d = Math.sqrt(
        4 * (1 - Math.cos(w1 * th - (m * 2 * Math.PI) / 5)) +
          4 * (1 - Math.cos(w2 * th - (m * 4 * Math.PI) / 5)),
      );
      if (d < best) best = d;
    }
  assert.ok(best > 0.04, `closest approach ${best}`);
});

test('frame: Givens schedule mixes exactly two axes mid-click, pure at detents', () => {
  for (let m = -7; m <= 12; m++) {
    const F = engine.frameAt('givens', m);
    for (let i = 0; i < n; i++) assert.ok(purity(F, i) > 1 - 1e-9, `detent ${m} axis ${i}`);
  }
  const Fm = engine.frameAt('givens', 3.5);
  let mixing = 0;
  for (let i = 0; i < n; i++) if (purity(Fm, i) < 1 - 1e-6) mixing++;
  assert.equal(mixing, 2);
  assert.ok(legibility(engine.frameAt('logp', 2)) > 1 - 1e-9);
});

test('wheel: parking counts and the evidence shift, as accepted', () => {
  const entries = wheelEntries(data);
  assert.equal(entries.length, 10);
  for (const e of entries)
    for (const v of e.vector) assert.ok(Math.abs(v) <= 1 + 1e-9, `${e.id} out of unit range`);
  assert.equal(parkedCount(entries, engine.frameAt('logp', 0)), 7);
  assert.equal(parkedCount(entries, engine.frameAt('logp', 3)), 4);
  const a05 = entries.find((e) => e.id === 'A05');
  assert.ok(a05 && a05.alt);
  assert.ok(Math.abs(a05.vector[a05.alt.index] - 0.4) < 1e-9);
  assert.ok(Math.abs(a05.alt.value - 0.8) < 1e-9);
});

test('scaffold: floors, lane movement and parking, as accepted', () => {
  const kd = scaffold(data, 'kinddef');
  assert.deepEqual(kd.floors, [-4, 0, 0.6309, 1, 2, 4, 7, 8, 14, 21]);
  assert.equal(kd.parked.length, 5);
  const haus = scaffold(data, 'haus');
  assert.deepEqual(haus.placed.map((p) => p.id), ['C02']);
  const cx = scaffold(data, 'complex');
  assert.deepEqual(cx.placed.map((p) => p.id), ['E02']);
  const real = scaffold(data, 'real');
  const e02r = real.placed.find((p) => p.id === 'E02');
  const e02c = cx.placed.find((p) => p.id === 'E02');
  assert.ok(e02r && e02c && e02r.value !== e02c.value, 'E02 moves between lanes');
  const stack = scaffold(data, 'stack');
  assert.deepEqual(stack.floors, [-4, 1, 4]);
});

test('charts: the accepted incarnation profiles', () => {
  assert.equal(data.chartOrder.length, 10);
  const abelian = chartProfile(data.charts.get('abelian')!);
  assert.equal(abelian.dashed, 0);
  const absolute = chartProfile(data.charts.get('absolute')!);
  assert.equal(absolute.dashed, 4);
  assert.equal(absolute.ghosts, 2);
  const global = chartProfile(data.charts.get('global')!);
  assert.equal(global.edges, 9);
  assert.equal(global.dashed, 3);
  assert.equal(global.identities, 2);
});

test('constellations: M04 complete and established; h1E keeps its empty socket', () => {
  const m04 = constellation(data, 'global', 'm04');
  assert.equal(m04.length, 5);
  assert.ok(m04.every((d) => d.ref !== null && d.record!.status === 'registered'));
  const h1e = constellation(data, 'global', 'h1e');
  assert.equal(h1e.filter((d) => d.ref === null).length, 1);
  assert.equal(h1e.filter((d) => d.record?.status === 'intake').length, 3);
});

test('route: nine steps, full chip rows, the gap at the end', () => {
  assert.equal(data.route.steps.length, 9);
  for (const s of data.route.steps) assert.equal(s.chips.length, 5);
  const last = data.route.steps[8];
  assert.ok(last.nodes.includes('a12'));
  assert.ok(data.route.nodes['a12'].ghost);
});
