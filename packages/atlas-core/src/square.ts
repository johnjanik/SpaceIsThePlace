/* A curve comes back from its classifying map as the pullback of the universal
   family (VI02). The five steps with their inputs and results are those of the
   review fixture docs/review/classif.json. A control changes one thing, and
   trial() says which step fails first. scripts/build_evidence_view.py asks
   scripts/check_square.py the same question, and squareProblems compares the two
   answers and calculates the numbers again. No invariant closes the square: it
   needs a named comparison. */
import type { AtlasData } from './types.js';
import { claimClosure, claimVerdict, type EvidenceFilter, type Verdict } from './evidence.js';
import { workedCurve } from './inclusions.js';
import { scaling, type Stop } from './observation.js';

export interface SquareTerm {
  kind: string;
  record?: string;
  label: string;
  text: string;
}

export interface SquareStep {
  id: string;
  label: string;
  short: string;
  type: string;
  /** Named inputs. The two legs of the pullback are an ordered pair. */
  roles: Record<string, string | string[]>;
  out: string;
  witness: string[];
}

export interface SquareArrow {
  id: string;
  from: string;
  to: string;
  label: string;
  text: string;
  /** The step it draws. Every other arrow cites claims. */
  step?: string;
  claims?: string[];
}

type Pair = [number, number];

/** The curve y² = x³ + ax + b for at = [a, b]. */
export interface CurveNumbers {
  at: Pair;
  equation: string;
  discriminant: number;
  j: string;
}

export interface SquareNumbers {
  source: CurveNumbers;
  lift: CurveNumbers;
  /** (a, b) becomes (u⁴a, u⁶b) for this u. */
  scale: number;
  map: string;
  inverse: string;
  /** The other isomorphism over ℚ that keeps the origin. */
  second: string;
  factor: string;
  jump: string;
  /** Where the comparison sends the four rational points. */
  points: [string, string][];
  field: string;
  /** Scaling before extending the field, and after it. */
  orders: Pair[];
  twist: CurveNumbers & { needs: string; map: string };
}

/** The one thing that a control changes. */
export type SquareChange =
  | { kind: 'reverse'; arrow: string }
  | { kind: 'origin'; point: Pair }
  | { kind: 'lift'; at: Pair }
  | { kind: 'omit'; term: string }
  | { kind: 'map'; map: 'double' };

/** How a step fails: a map runs the wrong way, marks do not meet, no scale fits, an input is missing, or no inverse exists. */
export type Failure = 'kind' | 'direction' | 'origin' | 'scale' | 'input' | 'inverse';

export interface SquareStop {
  id: string;
  group: string;
  picture: 'tether' | 'square' | 'origin' | 'line' | 'chart' | 'field';
  /** The step this stop builds. */
  step?: string;
  change?: SquareChange;
  /** The step that the change breaks, and how. */
  breaks?: string;
  fails?: Failure;
  /** What has another name, or is drawn in another way, on this step alone. */
  shows?: { labels?: Record<string, string>; arrows?: Record<string, Partial<Pick<SquareArrow, 'from' | 'to' | 'label' | 'text'>>> };
  short: string;
  label: string;
  claims: string[];
  cites?: string[];
  says: string;
  limit: string;
  path?: Stop;
}

export interface SquareSet {
  id: string;
  kind: 'square';
  anchor: string;
  /** The two ends of the line for the reader. */
  entries: [string, string];
  relation: string;
  label: string;
  status: string;
  reviewer: { name: string; date?: string } | null;
  source: string;
  signature: string;
  fixture: string;
  text: string;
  scope: { key: string; text: string };
  terms: Record<string, SquareTerm>;
  steps: SquareStep[];
  /** The corners. A mark is the origin as it appears there. */
  nodes: Record<string, { label: string; text: string; mark?: string }>;
  arrows: SquareArrow[];
  /** Curves of the family that the picture shows. Their order and distance say nothing. */
  members: (CurveNumbers & { id: string; label: string })[];
  worked: { chart: string; comparison: string; doubling: string; twist: string; extended: string; j: [string, string]; points: string; numbers: SquareNumbers };
  /** Corners in millimetres. U and E04 are placed by the first curve of the family. */
  layout: Record<string, Pair>;
  stops: SquareStop[];
}

/** What each type of step takes and gives, what its claim states, and which inputs its arrow joins. */
const PORTS: Record<string, { in: Record<string, string | string[]>; out: string; states: string; ends: [string, string] }> = {
  'ET10.universal-family': { in: { classifier: 'classifier', problem: 'problem' }, out: 'universal-family', states: 'universal-family', ends: ['out', 'classifier'] },
  'ET10.classifying-map': { in: { base: 'test-scheme', classifier: 'classifier', family: 'pointed-family' }, out: 'classifying-map', states: 'classifying-point', ends: ['base', 'classifier'] },
  'ET09.base-change': { in: { legs: ['classifying-map', 'universal-family'] }, out: 'pointed-family', states: 'family-pullback', ends: ['out', 'legs'] },
  'ET04.sameness-witness': { in: { source: 'pointed-family', target: 'pointed-family', notion: 'notion' }, out: 'pointed-isomorphism', states: 'pointed-isomorphism', ends: ['source', 'target'] },
  'ET12.cartesian': {
    in: { map: 'classifying-map', projection: 'universal-family', family: 'pointed-family', pullback: 'pointed-family', comparison: 'pointed-isomorphism' },
    out: 'cartesian-square', states: 'cartesian-square', ends: ['family', 'projection'],
  },
};

/* ---------------- the worked curves ---------------- */

const signed = (n: number | string) => String(n).replace('-', '−');
const gcd = (a: number, b: number): number => (b ? gcd(b, a % b) : Math.abs(a));
const sup = (n: number) => [...String(n)].map((c) => '⁰¹²³⁴⁵⁶⁷⁸⁹'[Number(c)]).join('');
const pointText = ([x, y]: Pair) => `(${signed(x)}, ${signed(y)})`;

export function curveNumbers([a, b]: Pair): CurveNumbers {
  const part = (c: number, x: string) => (c === 0 ? '' : ` ${c < 0 ? '−' : '+'} ${Math.abs(c) === 1 && x ? '' : Math.abs(c)}${x}`);
  const cube = 4 * a ** 3 + 27 * b ** 2;
  const g = gcd(6912 * a ** 3, cube) * Math.sign(cube);
  const [n, d] = [(6912 * a ** 3) / g, cube / g];
  return { at: [a, b], equation: `y² = x³${part(a, 'x')}${part(b, '')}`, discriminant: -16 * cube, j: signed(d === 1 ? n : `${n}/${d}`) };
}

/** Everything that the example shows, from the curve, the scale u and the second curve with the same j. The field is ℚ(√2), whose numbers are pairs p + q√2. */
export function squareNumbers(source: Pair, u: number, twist: Pair): SquareNumbers {
  const times = ([p, q]: Pair, [r, s]: Pair): Pair => [p * r + 2 * q * s, p * s + q * r];
  const power = (t: Pair, n: number): Pair => (n ? times(t, power(t, n - 1)) : [1, 0]);
  const text = ([p, q]: Pair, name: string) => (q ? `${p ? `(${p} + ${q}√2)` : `${q}√2`} ${name}` : `${signed(p)}${name}`);
  const map = (t: Pair) => `(x, y) ↦ (${text(power(t, 2), 'x')}, ${text(power(t, 3), 'y')})`;
  const lift: Pair = [source[0] * u ** 4, source[1] * u ** 6];
  const root: Pair = [0, 1];
  const extended = [4, 6].map((n, i) => times(power([u, 0], n), [source[i], 0]));
  const [from, to] = [curveNumbers(source), curveNumbers(lift)];
  return {
    source: from,
    lift: to,
    scale: u,
    map: map([u, 0]),
    inverse: `(x, y) ↦ (x/${u ** 2}, y/${u ** 3})`,
    second: map([-u, 0]),
    factor: `2${sup(Math.log2(u ** 6))}`,
    jump: `2${sup(Math.log2(to.discriminant / from.discriminant))}`,
    /* All four lie on the axis y = 0, or at infinity. */
    points: (workedCurve(source[0])?.points ?? []).map((p) => [p, p === 'O' ? 'O' : p.replace(/\d+(?=,)/, (x) => String(Number(x) * u ** 2))]),
    field: 'ℚ(√2)',
    orders: [lift, extended.map(([p, q]) => (q ? NaN : p)) as Pair],
    twist: { ...curveNumbers(twist), needs: `u⁴ = ${twist[0] / source[0]}`, map: scaling(source[0], twist[0], 2) === '√2' ? map(root) : '' },
  };
}

/* ---------------- what a change breaks ---------------- */

/** Whether the point of the chart lies over the map of E. It does exactly when some scale in ℚ carries the equation of E to its own. */
function liftFails({ source, lift }: SquareNumbers, change?: SquareChange): Failure | null {
  /* E has b = 0, so u⁶b = 0 as well. */
  const [a, b] = change?.kind === 'lift' ? change.at : lift.at;
  return b !== 0 || scaling(source.at[0], a) === null ? 'scale' : null;
}

/** Whether the comparison still works: it must carry mark to mark, and it must have an inverse. */
function comparisonFails({ source }: SquareNumbers, change?: SquareChange): Failure | null {
  /* x ↦ u²x, y ↦ u³y keeps the point at infinity and carries every other point to one with coordinates. */
  if (change?.kind === 'origin') return 'origin';
  if (change?.kind === 'map') return doubled(source.at[0]).length > 1 ? 'inverse' : null;
  return null;
}

/** Each rational point x of y² = x³ + ax with 2x. */
const doubles = (a: number): [string, string][] => {
  const c = workedCurve(a);
  return (c?.points ?? []).map((p, i) => [p, c!.points[c!.moves[p][i]]]);
};
const doubled = (a: number) => doubles(a).filter(([, q]) => q === 'O');

/** The first step that fails when one thing is changed, and how. Null means that nothing fails. */
export function trial(set: SquareSet, change?: SquareChange): { step: string; fails: Failure } | null {
  const kindOf = (t: string) => set.terms[t]?.kind;
  for (const s of set.steps) {
    const roles: Record<string, string | string[]> = { ...s.roles };
    if (change?.kind === 'reverse' && s.out === change.arrow) Object.assign(roles, { base: roles.classifier, classifier: roles.base });
    if (change?.kind === 'omit') for (const r of Object.keys(roles)) if ([roles[r]].flat().includes(change.term)) delete roles[r];
    for (const [role, want] of Object.entries(PORTS[s.type]?.in ?? {})) {
      if (!(role in roles)) return { step: s.id, fails: 'input' };
      if ([roles[role]].flat().map(kindOf).join() !== [want].flat().join())
        return { step: s.id, fails: role === 'base' && kindOf(roles.classifier as string) === want ? 'direction' : 'kind' };
    }
    const test = ({ 'ET09.base-change': liftFails, 'ET04.sameness-witness': comparisonFails } as Record<string, typeof liftFails>)[s.type];
    const fails = test?.(set.worked.numbers, change) ?? null;
    if (fails) return { step: s.id, fails };
  }
  return null;
}

/** A failure in words. */
function because(set: SquareSet, step: SquareStep, fails: Failure, change: SquareChange): string {
  const name = (t: string | string[]) => set.terms[[t].flat()[0]]?.label ?? String(t);
  const { source } = set.worked.numbers;
  if (fails === 'direction') return `${name(step.out)} has to start at ${name(step.roles.base)} and end at ${name(step.roles.classifier)}`;
  if (fails === 'origin' && change.kind === 'origin') return `${name(step.out)} sends ${pointText(change.point)} to ${pointText([change.point[0] * set.worked.numbers.scale ** 2, change.point[1] * set.worked.numbers.scale ** 3])}, and the marked point of ${name(step.roles.target)} is the point at infinity`;
  if (fails === 'scale' && change.kind === 'lift') return `u⁴ = ${change.at[0] / source.at[0]} has no rational solution, so ${pointText(change.at)} does not lie over ${name(step.roles.legs)}`;
  if (fails === 'input' && change.kind === 'omit') return `${name(change.term)} is missing`;
  if (fails === 'inverse') return `x ↦ 2x sends ${doubled(source.at[0]).length} rational points to O, so it has no inverse`;
  return 'an input has the wrong kind';
}

/* ---------------- queries ---------------- */

export const squareSet = (data: AtlasData, id: string): SquareSet | null => {
  const c = data.evidence?.comparisons?.[id];
  return c?.kind === 'square' ? c : null;
};

/** The squares that open at a record: at the classifier, and at the curve on the other end of the line. */
export function squaresAt(data: AtlasData, recordId: string): SquareSet[] {
  return Object.values(data.evidence?.comparisons ?? {}).filter((c): c is SquareSet => c.kind === 'square' && c.entries.includes(recordId));
}

/** Not built yet, standing, broken by the reader's change, waiting for a result that is gone, left out by the reader, or without evidence. */
export type StepState = 'ahead' | 'ok' | 'broken' | 'waiting' | 'omitted' | 'unavailable';

export type SquareStepView = SquareStep & { state: StepState; verdict: Verdict; inputs: (SquareTerm & { id: string })[]; output: SquareTerm };

export interface SquareView {
  set: SquareSet;
  stop: SquareStop;
  steps: SquareStepView[];
  /** The step that this stop builds or breaks. */
  step: SquareStepView | null;
  /** An arrow of a step has its state. A step does not draw every arrow. */
  arrows: (SquareArrow & { state: StepState; verdict: Verdict; drawn: boolean })[];
  /** The corners and the terms with the names they have on this step. */
  corners: SquareSet['nodes'];
  terms: SquareSet['terms'];
  /** A family stands as long as the step that builds it. Everything else is given. */
  nodes: Record<string, StepState>;
  /** One line for each input of a step, from the step that made it, or from null when it is given. */
  wires: { term: string; from: string | null; to: string }[];
  /** Whether this step speaks about equations. The five steps that build the square hold for every curve. */
  counted: boolean;
  /** The point of the chart in use, and the curve of the family that it belongs to. A map that ends at Spec ℚ belongs to no curve. */
  lift: CurveNumbers;
  over: string | null;
  /** Where the comparison in use sends the four rational points. */
  sends: [string, string][];
  /** Whether the two ways from E to the classifier agree, and whether that makes E the pullback. */
  cell: 'none' | 'commutes' | 'cartesian';
  /** The signs in the square: a right angle at each corner that is a pullback, and a double arrow between the two ways from one corner to the classifier. */
  angles: string[];
  joins: string | null;
  verdict: Verdict;
  preview: boolean;
  claims: string[];
  accepted: number;
}

const FINE: Verdict = { ok: true, reason: '' };
/** The pictures of the two corners that are not part of the square. There the long arrow over P would be in the way. */
const APART: Record<string, SquareStop['picture'][]> = { W: ['chart', 'field'], line: ['line'] };

export function square(data: AtlasData, id: string, stopId: string, filter: EvidenceFilter = 'reviewed'): SquareView | null {
  const view = data.evidence;
  const set = squareSet(data, id);
  const stop = set?.stops.find((s) => s.id === stopId);
  if (!view || !set || !stop) return null;
  const check = (ids: readonly string[]) => ids.map((c) => claimVerdict(view, c, filter)).find((v) => !v.ok) ?? FINE;
  const { change } = stop;
  const hit = change ? trial(set, change) : null;
  const reached = stop.step ? set.steps.findIndex((s) => s.id === stop.step) + 1 : stop.picture === 'tether' ? 0 : set.steps.length;
  const verdict = check(stop.claims);
  const { labels = {}, arrows: other = {} } = verdict.ok ? stop.shows ?? {} : {};
  const named = <T extends { label: string }>(all: Record<string, T>): Record<string, T> => Object.fromEntries(Object.entries(all).map(([k, x]) => [k, { ...x, label: labels[k] ?? x.label }]));
  const [terms, corners] = [named(set.terms), named(set.nodes)];
  const gone = new Set<string>();
  const steps = set.steps.map((s, i): SquareStepView => {
    const inputs = Object.values(s.roles).flat();
    const evidence = check(s.witness);
    const lost = inputs.find((t) => gone.has(t));
    const [state, reason]: [StepState, string] = !evidence.ok ? ['unavailable', evidence.reason]
      : hit?.step === s.id ? (verdict.ok ? ['broken', because(set, s, hit.fails, change!)] : ['unavailable', verdict.reason])
      : change?.kind === 'omit' && s.out === change.term ? ['omitted', 'you left it out']
      : lost ? ['waiting', `needs ${set.terms[lost].label}`]
      : ['ok', ''];
    if (state !== 'ok') gone.add(s.out);
    return { ...s, state: i < reached ? state : 'ahead', verdict: { ok: state === 'ok', reason }, inputs: inputs.map((t) => ({ id: t, ...terms[t] })), output: terms[s.out] };
  });
  const arrows = set.arrows.map((a) => {
    const s = steps.find((x) => x.id === a.step);
    const verdict = s?.verdict ?? check(a.claims ?? []);
    const state = s?.state ?? (verdict.ok ? 'ok' as const : 'unavailable' as const);
    const own = [a.from, a.to].find((n) => APART[n]);
    const drawn = own ? APART[own].includes(stop.picture)
      : state === 'ahead' ? stop.picture === 'tether' && s!.output.kind === 'classifying-map'
      : !(s?.id === set.steps[set.steps.length - 1].id && state === 'ok' && Object.values(APART).flat().includes(stop.picture));
    return { ...a, ...other[a.id], state, verdict, drawn };
  });
  const claims = claimClosure(view, [...stop.claims, ...(stop.cites ?? []), ...set.steps.flatMap((s) => s.witness)]);
  const { source, lift: chosen, points } = set.worked.numbers;
  const lift = change?.kind === 'lift' ? curveNumbers(change.at) : chosen;
  const cell = steps[steps.length - 1].state === 'ok' ? 'cartesian' : change?.kind === 'map' && verdict.ok ? 'commutes' : 'none';
  /* The pullback, and the curve that is compared with it. */
  const [pulled, curve] = ['family-pullback', 'cartesian-square'].map((x) => steps.find((s) => PORTS[s.type].states === x)!);
  const [P, E] = [pulled, curve].map((s) => set.arrows.find((a) => a.id === s.id)!.from);
  const signed = stop.picture === 'square' && pulled.state === 'ok';
  return {
    set,
    stop,
    steps,
    step: steps.find((s) => s.id === (stop.step ?? hit?.step)) ?? null,
    arrows,
    corners,
    terms,
    counted: verdict.ok && !stop.step && [...stop.claims, ...(stop.cites ?? [])].some((c) => c === set.worked.chart || c === set.worked.comparison),
    nodes: Object.fromEntries(Object.keys(set.nodes).map((n) => [n, steps.find((s) => s.output.kind.endsWith('family') && set.arrows.find((a) => a.id === s.id)?.from === n)?.state ?? 'ok'])),
    wires: steps.flatMap((s) => s.inputs.map((t) => ({ term: t.id, from: set.steps.find((x) => x.out === t.id)?.id ?? null, to: s.id }))),
    lift,
    over: change?.kind === 'reverse' ? null : set.members.find((m) => m.at[1] === 0 && lift.at[1] === 0 && scaling(m.at[0], lift.at[0]) !== null)?.id ?? null,
    sends: change?.kind === 'map' ? doubles(source.at[0]) : points,
    cell,
    angles: signed ? [P, ...(cell === 'cartesian' ? [E] : [])] : [],
    joins: !signed || !verdict.ok ? null : cell !== 'none' ? E : change ? null : P,
    verdict,
    preview: !set.reviewer?.name,
    claims,
    accepted: claims.filter((c) => view.claims[c]?.editStatus === 'accepted').length,
  };
}

/** The ten arrows of the picture, each in the direction in which it is drawn. */
const ARROWS: Record<string, string> = {
  over: 'E01 SpecQ', universal: 'U E04', classify: 'SpecQ E04', restrict: 'P SpecQ', second: 'P U',
  identify: 'E01 P', square: 'E01 U', lift: 'SpecQ W', chart: 'W E04', coarse: 'E04 line',
};

/** What the build must get right about the square, checked again in the viewer. */
export function squareProblems(data: AtlasData, set: SquareSet): string[] {
  const out: string[] = [];
  const view = data.evidence!;
  const fail = (m: string) => out.push(`${set.id}: ${m}`);
  const edge = data.edges.find((e) => e.id === set.relation);
  if (!edge || set.anchor !== edge.a || set.entries.join() !== [edge.a, edge.b].join()) fail(`must be entered at the two ends of ${set.relation}`);

  const maker = (t: string) => set.steps.findIndex((s) => s.out === t);
  /** A corner is given, or it is where the arrow of its step starts. */
  const corner = (t: string) => (set.nodes[t] ? t : set.arrows.find((a) => a.id === set.steps[maker(t)]?.id)?.from);
  set.steps.forEach((s, i) => {
    const ports = PORTS[s.type];
    if (!ports) return fail(`${s.id}: ${s.type} builds no square`);
    const c = view.claims[s.witness[0]];
    if (s.witness.length !== 1 || c?.subject.ref !== set.relation || c.predicate !== ports.states) fail(`${s.id}: no claim on ${set.relation} states ${ports.states}`);
    if (set.terms[s.out]?.kind !== ports.out) fail(`${s.id}: ${s.out} is no ${ports.out}`);
    const rests = claimClosure(view, s.witness);
    for (const t of Object.values(s.roles).flat()) {
      const from = maker(t);
      if (from >= i || (from >= 0 && !rests.includes(set.steps[from].witness[0]))) fail(`${s.id}: does not rest on the step that gives ${t}`);
    }
    const arrow = set.arrows.find((a) => a.id === s.id);
    const [a, b] = ports.ends.map((r) => corner(r === 'out' ? s.out : [s.roles[r]].flat()[0]));
    if (!arrow || arrow.step !== s.id || arrow.from !== a || arrow.to !== b) fail(`${s.id}: its arrow must run from ${a} to ${b}`);
  });
  const early = trial(set);
  if (early) fail(`${early.step}: fails before anything is changed`);
  for (const a of set.arrows) if (!set.nodes[a.from] || !set.nodes[a.to] || !(a.step ? maker(set.steps.find((s) => s.id === a.step)?.out ?? '') >= 0 : a.claims?.length)) fail(`${a.id}: an arrow joins two corners and has a step or a claim`);
  if (Object.keys(set.nodes).some((n) => set.layout[n]?.length !== 2 || !set.layout[n].every(Number.isInteger))) fail('the picture leaves out a corner');
  if (new Set(Object.values(set.layout).map(String)).size !== Object.keys(set.nodes).length) fail('two corners stand at one place');
  if (set.arrows.length !== Object.keys(ARROWS).length || set.arrows.some((a) => ARROWS[a.id] !== `${a.from} ${a.to}` || (a.id === 'second' && a.step !== 'restrict'))) fail('the picture draws ten arrows, each in one direction');

  /* Sorted keys, so that only values are compared. */
  const flat = (x: unknown) => JSON.stringify(x, (_, v) => (v && typeof v === 'object' && !Array.isArray(v) ? Object.fromEntries(Object.entries(v).sort()) : v));
  const { numbers: w } = set.worked;
  if (w.source.at[1] !== 0) fail('the example must have the form y² = x³ + ax');
  if (flat(squareNumbers(w.source.at, w.scale, w.twist.at)) !== flat(w)) fail('the two calculations of the example disagree');
  if (set.members.some((m) => flat({ ...m, ...curveNumbers(m.at) }) !== flat(m)) || flat([w.source.at, w.twist.at]) !== flat(set.members.slice(0, 2).map((m) => m.at))) fail('the picture shows other curves');
  if (set.members.length !== 4 || new Set(set.members.map((m) => m.j)).size !== 3) fail('the picture shows four curves, and only the first two share a j-invariant');
  const says = (i: string) => view.claims[i]?.value;
  if (says(set.worked.comparison) !== w.map || flat(set.worked.j.map(says)) !== flat([w.source.j, w.twist.j])) fail('a claim states another value');

  if (set.stops.flatMap((s) => s.step ?? []).join() !== set.steps.map((s) => s.id).join()) fail('the stops must follow the steps in order');
  if (set.stops[0]?.picture !== 'tether' || ['origin', 'line', 'chart'].some((x) => !set.stops.some((s) => s.picture === x && !s.change))) fail('a corner opens a closer look that no stop shows');
  /* A change and a closer look rest on the claims that state their numbers. */
  const { chart, comparison, doubling, twist, j } = set.worked;
  const [classify, identify, last] = ['classify', 'identify', 'square'].map((id) => set.steps.find((s) => s.id === id)?.witness ?? []);
  const support: Record<string, string[]> = {
    reverse: classify, origin: [...identify, comparison], lift: [twist, ...j], omit: [...last, comparison], map: [doubling],
    'see line': [twist, ...j], 'see chart': [chart, comparison], 'see field': [comparison],
  };
  const changed = new Set(set.stops.filter((s) => s.change).map((s) => s.group));
  if (changed.size !== 1 || set.stops.some((s) => !s.change && changed.has(s.group))) fail('the changes, and nothing else, stand in one row');
  for (const s of set.stops) {
    if (s.step && (s.change || s.picture !== 'square')) fail(`${s.id}: a step builds the square and changes nothing`);
    if (s.change?.kind === 'lift' && flat(s.change.at) !== flat(w.twist.at)) fail(`${s.id}: the text and the table are about ${w.twist.equation}`);
    if (s.change?.kind === 'origin' && !s.says.includes(pointText(s.change.point))) fail(`${s.id}: the text names another point`);
    const want = support[s.change?.kind ?? 'see ' + s.picture] ?? [];
    if (want.some((c) => !s.claims.includes(c))) fail(`${s.id}: must rest on ${want.join(', ')}`);
    const hit = s.change ? trial(set, s.change) : null;
    if (hit?.step !== s.breaks || hit?.fails !== s.fails) fail(`${s.id}: this change breaks ${hit?.step ?? 'nothing'}, not ${s.breaks ?? 'nothing'}`);
    if (s.path && s.path.chips.map((c) => c[0]).join() !== data.principles.map((p) => p.id).join()) fail(`${s.id}: a stop has one chip per principle, in order`);
  }
  return out;
}
