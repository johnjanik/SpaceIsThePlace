/* VI02 exit tests: the square over the classifier. Moving the origin, leaving
   out the comparison or turning the classifying map around breaks the step it
   concerns, equal j never closes the square, and Return leads back to the end
   of the line where the reader came in. No DOM. */
import { strict as assert } from 'node:assert';
import test from 'node:test';
import {
  HOME, claimVerdict, compareAt, comparisonStops, curveNumbers, decodeNav, encodeNav, follow, origin, pick, realPieces, reviveNav, square, squareNumbers, squareSet,
  squaresAt, stepObservation, trial, validateEvidence, visit, type AtlasData, type SquareSet,
} from '../src/index.js';
import { changed, load, sign } from './atlas.js';

const data = load();
const set = squareSet(data, 'classifier')!;
const at = (stop: string, d = data, filter: 'reviewed' | 'accepted' = 'reviewed') => square(d, 'classifier', stop, filter)!;
const states = (stop: string, d = data) => at(stop, d).steps.map((s) => s.state).join(' ');
const STEPS = ['universal', 'classify', 'restrict', 'identify', 'square'];
const BREAKS = ['reversed', 'other-origin', 'same-j', 'no-comparison', 'doubling'];
const STOPS = ['tether', ...STEPS, 'origin', 'coarse', 'example', 'extend', ...BREAKS];
const stopOf = (s: SquareSet, id: string) => s.stops.find((x) => x.id === id)!;
const arrowOf = (s: SquareSet, id: string) => s.arrows.find((x) => x.id === id)!;
/** The problems of an altered packet. */
const broken = (f: (s: SquareSet, d: AtlasData) => void) => validateEvidence(changed((d) => f(squareSet(d, 'classifier')!, d))).join(' · ');

test('square: five steps build E from its map', () => {
  assert.deepEqual(validateEvidence(data), []);
  assert.deepEqual(set.stops.map((s) => s.id), STOPS);
  assert.deepEqual(set.steps.map((s) => [s.type, s.out, s.witness.join()]), [
    ['ET10.universal-family', 'U/M', 'CLM-0333'],
    ['ET10.classifying-map', 'f', 'CLM-0077'],
    ['ET09.base-change', 'P/S', 'CLM-0334'],
    ['ET04.sameness-witness', 'alpha', 'CLM-0335'],
    ['ET12.cartesian', 'square-2-cell', 'CLM-0336'],
  ]);
  assert.deepEqual(['tether', ...STEPS].map((s) => states(s)), [
    'ahead ahead ahead ahead ahead', 'ok ahead ahead ahead ahead', 'ok ok ahead ahead ahead', 'ok ok ok ahead ahead', 'ok ok ok ok ahead', 'ok ok ok ok ok',
  ]);
  /* What is given stands from the start. U and P appear with the step that builds them. */
  assert.deepEqual(['tether', 'universal', 'restrict'].map((s) => Object.entries(at(s).nodes).filter(([, x]) => x === 'ahead').map(([n]) => n)), [['P', 'U'], ['P'], []]);
  for (const s of STEPS) assert.deepEqual([at(s).step!.id, at(s).step!.state, at(s).stop.claims], [s, 'ok', at(s).step!.witness]);
  /* The dependency graph comes from the inputs. */
  assert.deepEqual(at('square').wires.filter((w) => w.to === 'square').map((w) => [w.from, w.term]), [['classify', 'f'], ['universal', 'U/M'], [null, 'E01'], ['restrict', 'P/S'], ['identify', 'alpha']]);
  assert.deepEqual(at('square').wires.filter((w) => w.from === null).map((w) => w.term), ['E04', 'pointed-elliptic', 'SpecQ', 'E04', 'E01', 'E01', 'SN02', 'E01']);
  assert.deepEqual([at('tether').preview, at('tether').accepted], [true, 0]);
  assert.deepEqual([square(data, 'classifier', 'nowhere'), square(data, 'inclusions', 'member')], [null, null]);
  assert.deepEqual(['E04', 'E01', 'E02'].map((r) => squaresAt(data, r).length), [1, 1, 0]);
});

test('square: one change breaks one step, and what rests on it waits', () => {
  assert.equal(trial(set), null);
  assert.deepEqual(BREAKS.map((s) => [s, states(s), at(s).step!.id, at(s).step!.verdict.reason]), [
    ['reversed', 'ok broken waiting waiting waiting', 'classify', 'f_E has to start at Spec ℚ and end at E04'],
    ['other-origin', 'ok ok ok broken waiting', 'identify', 'α sends (0, 0) to (0, 0), and the marked point of P is the point at infinity'],
    ['same-j', 'ok ok broken waiting waiting', 'restrict', 'u⁴ = 4 has no rational solution, so (−4, 0) does not lie over f_E'],
    ['no-comparison', 'ok ok ok omitted broken', 'square', 'α is missing'],
    ['doubling', 'ok ok ok broken waiting', 'identify', 'x ↦ 2x sends 4 rational points to O, so it has no inverse'],
  ]);
  assert.deepEqual(at('reversed').steps.map((s) => s.verdict.reason).slice(2), ['needs f_E', 'needs P', 'needs f_E']);
  assert.deepEqual([at('reversed').nodes.P, at('reversed').nodes.U, arrowState('reversed', 'second'), arrowState('doubling', 'square')], ['waiting', 'ok', 'waiting', 'waiting']);
  assert.deepEqual([at('same-j').lift.equation, at('same-j').lift.j, at('other-origin').lift.equation], ['y² = x³ − 4x', '1728', 'y² = x³ − 16x']);
  assert.deepEqual([at('same-j').nodes.P, at('same-j').steps[3].verdict.reason, at('same-j').steps[4].verdict.reason], ['broken', 'needs P', 'needs P'], 'the pullback along f_E is never the other curve');
  /* The build and this module must name the same step and the same reason. */
  assert.match(broken((s) => { stopOf(s, 'reversed').breaks = 'restrict'; }), /reversed: this change breaks classify, not restrict/);
  assert.match(broken((s) => { stopOf(s, 'other-origin').fails = 'scale'; }), /other-origin: this change breaks identify/);
  assert.match(broken((s) => { stopOf(s, 'no-comparison').change = { kind: 'omit', term: 'f' }; }), /no-comparison: this change breaks restrict, not square/);
  assert.match(broken((s) => { delete stopOf(s, 'doubling').change; }), /doubling: this change breaks nothing, not identify/);
  assert.match(broken((s) => { delete s.steps[4].roles.comparison; }), /square: fails before anything is changed/);
});
const arrowState = (stop: string, arrow: string) => at(stop).arrows.find((a) => a.id === arrow)!.state;

test('square: equal j never closes it', () => {
  const works: number[] = [];
  for (let c = 1; c <= 400; c++) {
    assert.equal(curveNumbers([-c, 0]).j, '1728');
    const hit = trial(set, { kind: 'lift', at: [-c, 0] });
    if (hit) assert.deepEqual(hit, { step: 'restrict', fails: 'scale' });
    else works.push(c);
  }
  assert.deepEqual(works, [1, 16, 81, 256], 'only u⁴ · (−1, 0) lies over the map of E');
  assert.deepEqual(trial(set, { kind: 'lift', at: [16, 0] }), { step: 'restrict', fails: 'scale' });
  assert.deepEqual(trial(set, { kind: 'lift', at: [-16, 1] }), { step: 'restrict', fails: 'scale' });
  assert.match(broken((s) => { stopOf(s, 'same-j').change = { kind: 'lift', at: [-81, 0] }; }), /same-j: this change breaks nothing, not restrict/);
  /* With both curves and equal j in hand, the last step still lacks its input. */
  assert.equal(at('no-comparison').steps[4].inputs.find((t) => at('no-comparison').steps.find((s) => s.out === t.id)?.state === 'omitted')!.label, 'α');
});

test('square: the numbers of the example, calculated a second time', () => {
  const w = set.worked.numbers;
  assert.deepEqual([w.map, w.inverse, w.second, w.factor, w.jump], ['(x, y) ↦ (4x, 8y)', '(x, y) ↦ (x/4, y/8)', '(x, y) ↦ (4x, −8y)', '2⁶', '2¹²']);
  assert.deepEqual(squareNumbers([-1, 0], 2, [-4, 0]), w);
  assert.deepEqual([w.orders, w.twist.map], [[[-16, 0], [-16, 0]], '(x, y) ↦ (2x, 2√2 y)']);
  /* The map carries points of the first curve to points of the second, here with x of small height over many fields. */
  for (let x = -9; x <= 9; x++) for (let y = -9; y <= 9; y++) assert.equal((8 * y) ** 2 - (4 * x) ** 3 + 16 * 4 * x, 64 * (y * y - x ** 3 + x));
  assert.deepEqual([curveNumbers([0, 1]), curveNumbers([-1, 1])].map((c) => [c.equation, c.discriminant, c.j]), [['y² = x³ + 1', -432, '0'], ['y² = x³ − x + 1', -368, '−6912/23']]);
  for (const f of [
    (s: SquareSet) => { s.worked.numbers.scale = 3; },
    (s: SquareSet) => { s.worked.numbers.inverse = '(x, y) ↦ (x/8, y/4)'; },
    (s: SquareSet) => { s.worked.numbers.points[1][1] = '(4, 0)'; },
    (s: SquareSet) => { s.worked.numbers.orders[1] = [-4, 0]; },
  ]) assert.match(broken(f), /the two calculations of the example disagree/);
  assert.match(broken((s, d) => { d.evidence!.claims['CLM-0353'].value = '(x, y) ↦ (8x, 4y)'; }), /a claim states another value/);
  assert.match(broken((s, d) => { d.evidence!.claims['CLM-0319'].value = '0'; }), /a claim states another value/);
  assert.match(broken((s) => { s.members.reverse(); }), /the picture shows other curves/);
  assert.match(broken((s) => { s.members[2].discriminant = 432; }), /the picture shows other curves/);
});

test('square: what the picture draws comes from the calculation', () => {
  /* The curve of the family that the point of the chart belongs to. */
  assert.deepEqual(['example', 'extend', 'same-j', 'doubling', 'reversed'].map((s) => at(s).over), ['E', 'E', 'Et', 'E', null]);
  /* The equations stand where a step speaks about them, and never on the steps that hold for every curve. */
  assert.deepEqual(STOPS.filter((s) => at(s).counted), ['example', 'extend', 'other-origin', 'same-j', 'no-comparison']);
  /* W and the j-line have their own pictures. What a step calls by another name is told with that name. */
  const drawn = (s: string) => at(s).arrows.filter((a) => a.drawn).map((a) => a.id).join();
  assert.deepEqual(['tether', 'classify', 'square', 'coarse', 'example', 'same-j'].map(drawn), [
    'over,classify', 'over,universal,classify', 'over,universal,classify,restrict,second,identify,square', 'over,universal,classify,restrict,second,identify,coarse',
    'over,universal,classify,restrict,second,identify,lift,chart', 'over,universal,classify,restrict,second,identify,square,lift,chart',
  ]);
  const told = (s: string, i: string) => (({ from, to, label }) => [from, to, label])(at(s).arrows.find((a) => a.id === i)!);
  assert.deepEqual([told('square', 'classify'), told('reversed', 'classify')], [['SpecQ', 'E04', 'f_E'], ['E04', 'SpecQ', 'f_E']]);
  assert.deepEqual([told('example', 'lift')[2], told('same-j', 'lift')[2], told('square', 'square')[2], told('doubling', 'square')[2], told('no-comparison', 'square')[2]], ['(−16, 0)', '(−4, 0)', 'x ↦ (E, x)', 'x ↦ (E, 2x)', '']);
  assert.deepEqual(['example', 'extend'].map((s) => [at(s).corners.SpecQ.label, at(s).steps[1].inputs[0].label]), [['Spec ℚ', 'Spec ℚ'], ['Spec ℚ(√2)', 'Spec ℚ(√2)']]);
  assert.equal(at('extend', data, 'accepted').corners.SpecQ.label, 'Spec ℚ', 'and only with evidence');
  /* Doubling collects all four rational points at the mark. The chosen comparison keeps them apart. */
  const [first, last] = [at('example').sends, at('doubling').sends];
  assert.deepEqual(first, [['O', 'O'], ['(0, 0)', '(0, 0)'], ['(1, 0)', '(4, 0)'], ['(−1, 0)', '(−4, 0)']]);
  assert.deepEqual([last.map((p) => p[0]), last.map((p) => p[1])], [first.map((p) => p[0]), ['O', 'O', 'O', 'O']]);
  /* Agreement of the two ways is weaker than a pullback. */
  assert.deepEqual(STOPS.map((s) => at(s).cell), [...Array(5).fill('none'), ...Array(5).fill('cartesian'), 'none', 'none', 'none', 'none', 'commutes']);
  assert.ok(STOPS.every((s) => at(s, data, 'accepted').cell === 'none'), 'nothing agrees before the claims count');
  /* A right angle marks a pullback, a double arrow the agreement of two ways. After a change only what still holds has its sign. */
  const signs = (s: string, d = data, f: 'reviewed' | 'accepted' = 'reviewed') => [s, at(s, d, f).angles.join(), at(s, d, f).joins];
  assert.deepEqual(STOPS.map((s) => signs(s)).filter(([, a, j]) => a || j), [
    ['restrict', 'P', 'P'], ['identify', 'P', 'P'], ['square', 'P,E01', 'E01'], ['no-comparison', 'P', null], ['doubling', 'P', 'E01'],
  ]);
  assert.ok(STOPS.every((s) => signs(s, data, 'accepted').slice(1).join() === ','), 'and no sign without evidence');
});

test('square: every arrow belongs to a step or to a claim', () => {
  assert.match(broken((s) => { Object.assign(arrowOf(s, 'classify'), { from: 'E04', to: 'SpecQ' }); }), /classify: its arrow must run from SpecQ to E04/);
  assert.match(broken((s) => { arrowOf(s, 'identify').to = 'U'; }), /identify: its arrow must run from E01 to P/);
  assert.match(broken((s) => { delete arrowOf(s, 'chart').claims; }), /chart: an arrow joins two corners and has a step or a claim/);
  assert.match(broken((s) => { delete s.layout.P; }), /the picture leaves out a corner/);
  assert.match(broken((s) => { s.steps[2].witness = ['CLM-0333']; }), /restrict: no claim on classif states family-pullback/);
  assert.match(broken((s) => { s.steps[2].type = 'ET07.product'; }), /restrict: ET07.product builds no square/);
  assert.match(broken((s) => { s.terms['P/S'].kind = 'scheme'; }), /restrict: P\/S is no pointed-family/);
  assert.match(broken((s) => { s.steps.reverse(); }), /restrict: does not rest on the step that gives f/);
  assert.match(broken((s, d) => { d.evidence!.claims['CLM-0336'].dependsOn = ['CLM-0334']; }), /square: does not rest on the step that gives alpha/);
  assert.match(broken((s) => { s.entries.reverse(); }), /must be entered at the two ends of classif/);
  assert.match(broken((s) => { s.stops.splice(2, 1); }), /the stops must follow the steps in order/);
  assert.match(broken((s) => { stopOf(s, 'coarse').path!.chips.pop(); }), /coarse: a stop has one chip per principle, in order/);
});

test('square: what the picture cannot draw, or what contradicts its own text, is refused', () => {
  for (const [f, message] of [
    [(s) => { s.stops = s.stops.filter((x) => x.id !== 'coarse'); }, /a corner opens a closer look that no stop shows/],
    [(s) => { s.members.pop(); }, /the picture shows four curves/],
    [(s) => { s.layout.P = [] as never; }, /the picture leaves out a corner/],
    [(s) => { s.layout.P = s.layout.U; }, /two corners stand at one place/],
    [(s) => { Object.assign(arrowOf(s, 'second'), { from: 'U', to: 'P' }); }, /the picture draws ten arrows, each in one direction/],
    [(s) => { s.arrows = s.arrows.filter((a) => a.id !== 'over'); }, /the picture draws ten arrows, each in one direction/],
    [(s) => { stopOf(s, 'same-j').change = { kind: 'lift', at: [-9, 0] }; }, /same-j: the text and the table are about y² = x³ − 4x/],
    [(s) => { stopOf(s, 'other-origin').change = { kind: 'origin', point: [1, 0] }; }, /other-origin: the text names another point/],
    [(s) => { stopOf(s, 'doubling').claims = ['CLM-0333']; }, /doubling: must rest on CLM-0354/],
    [(s) => { stopOf(s, 'extend').group = stopOf(s, 'doubling').group; }, /the changes, and nothing else, stand in one row/],
  ] as [(s: SquareSet) => void, RegExp][]) assert.match(broken(f), message);
  /* An empty entry in the place of the reviewer signs nothing. */
  assert.equal(at('square', changed((d) => { squareSet(d, 'classifier')!.reviewer = {} as never; })).preview, true);
});

test('square: a blocked claim takes its step along, and nothing counts as accepted before a signature', () => {
  const d = changed((x) => Object.assign(x.evidence!.claims['CLM-0334'], { editStatus: 'blocked', reason: 'recount' }));
  assert.equal(states('square', d), 'ok ok unavailable unavailable unavailable', 'the later claims rest on it as well');
  assert.equal(states('doubling', d), 'ok ok unavailable unavailable unavailable', 'a change is not blamed for what is only without evidence');
  assert.match(at('square', d).steps[2].verdict.reason, /CLM-0334 is blocked: recount/);
  assert.deepEqual([at('restrict', d).nodes.P, at('restrict', d).nodes.U, at('restrict', d).verdict.ok], ['unavailable', 'ok', false]);
  assert.ok(at('square', data, 'accepted').steps.every((s) => s.state === 'unavailable'));
  const signed = sign(load());
  for (const s of STOPS) {
    assert.deepEqual(at(s, signed, 'accepted').steps.map((x) => x.state), at(s).steps.map((x) => x.state), s);
    assert.ok(at(s, signed, 'accepted').verdict.ok && !at(s, data, 'accepted').verdict.ok, s);
    assert.ok([...at(s).stop.claims, ...set.steps.flatMap((x) => x.witness)].every((c) => at(s).claims.includes(c)), 'the evidence list names every claim of the card');
  }
  assert.ok(claimVerdict(data.evidence!, 'CLM-0353').ok);
});

test('square: the drawn points lie on their curves', () => {
  for (const { at: [a, b] } of [...set.members, set.worked.numbers.lift]) {
    const pieces = realPieces(a, b);
    assert.equal(pieces.length, curveNumbers([a, b]).discriminant > 0 ? 2 : 1, 'two real pieces exactly when the discriminant is positive');
    for (const [x, y] of pieces.flat()) assert.ok(x === Infinity || Math.abs(y * y - (x ** 3 + a * x + b)) < 1e-9 * Math.max(1, Math.abs(x) ** 3), `${a} ${b} at ${x}`);
    const branch = pieces[pieces.length - 1];
    assert.deepEqual([Math.abs(branch[0][1]) < 1e-6, branch[48]], [true, [Infinity, Infinity]], 'the branch starts on the axis and runs through O');
  }
});

test('square state: opens at both ends of the line, runs in Scaffold and Route, and returns', () => {
  for (const end of ['E04', 'E01']) {
    const start = pick(data, HOME, end);
    const open = compareAt(data, start, 'classifier').nav;
    assert.deepEqual([open.view, open.anchor, open.focus, open.compare, open.observe], ['scaffold', 'E04', end, 'classifier', 'tether']);
    assert.deepEqual(['worlds', 'route', 'wheel'].map((v) => compareAt(data, { ...start, view: v as 'route' }, 'classifier').nav.view), ['scaffold', 'route', 'scaffold']);
    for (const s of STOPS) {
      for (const view of ['scaffold', 'route'] as const) {
        const n = visit(data, compareAt(data, start, 'classifier', s).nav, view);
        assert.deepEqual([n.compare, n.observe, n.view], ['classifier', s, view]);
        assert.deepEqual(decodeNav(data, encodeNav(n)), { nav: n, problems: [] });
        assert.deepEqual(reviveNav(data, n), { nav: n, problems: [] });
      }
    }
    assert.deepEqual([origin(open).focus, origin(open).view, origin(open).compare], [end, 'scaffold', null], 'back at the end where the reader came in');
    assert.equal(visit(data, open, 'worlds').compare, null);
  }
  const open = compareAt(data, pick(data, HOME, 'E04'), 'classifier').nav;
  assert.equal(encodeNav(open), 'anchor=E04&compare=classifier&observe=tether');
  assert.equal(encodeNav(compareAt(data, pick(data, HOME, 'E01'), 'classifier', 'square').nav), 'anchor=E04&focus=E01&compare=classifier&observe=square');
  assert.deepEqual(comparisonStops(data, 'classifier')!.stops, STOPS);
  assert.equal(stepObservation(data, compareAt(data, pick(data, HOME, 'E04'), 'classifier', 'doubling').nav, 1).observe, 'tether');
  assert.equal(stepObservation(data, { ...compareAt(data, pick(data, HOME, 'E04'), 'classifier', 'doubling').nav, view: 'route' }, 1).observe, 'doubling', 'a path has two ends');
  assert.match(compareAt(data, pick(data, HOME, 'E02'), 'classifier').problem, /starts at E04/);
  assert.match(compareAt(data, follow(data, pick(data, HOME, 'E01'), 'analytify').nav, 'classifier').problem, /starts at E04/);
});
