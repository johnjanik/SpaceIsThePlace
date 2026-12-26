/* The classes an object lies in, and the functor that leads there from outside
   (VI01). A boundary is drawn only for a property of the objects of one common
   universe. A functor is an arrow between two worlds and never a boundary.
   scripts/build_evidence_view.py checks the whole packet. inclusionProblems
   checks the inclusions, the functor, the overlaps, the order, the drawing and
   the worked curve again, with its own arithmetic. Slots, scopes and the claims
   and texts of the steps are checked in the build only. */
import type { AtlasData } from './types.js';
import { claimClosure, claimVerdict, type EvidenceFilter, type Verdict } from './evidence.js';
import type { Stop } from './observation.js';

export interface ClassTerm {
  kind: 'universe' | 'predicate' | 'groupoid';
  /** The class whose members a property speaks about. */
  on?: string;
  label: string;
  text: string;
}

export interface Specimen {
  id: string;
  label: string;
  text: string;
  /** Yes or no per class. A class that is left out has no statement here. */
  in: Record<string, boolean>;
}

export interface InclusionLink {
  over: string;
  from: string;
  to: string;
  label: string;
  steps: string[];
  slots: Record<string, string>;
  result: string;
  scope: { key: string; text: string };
  witness: string[];
  /** For an inclusion: an example that lies only in the larger class. */
  outside?: string;
}

export interface Overlap {
  id: string;
  label: string;
  first: string;
  second: string;
  claim: string;
  /** The joint witness, or null while nobody has decided the overlap. */
  both: string | null;
  firstOnly: string;
  secondOnly: string;
  neither: string;
}

export interface InclusionStop {
  id: string;
  group: string;
  picture: 'regions' | 'curve' | 'order';
  /** The links this stop is about, the leading one first. */
  links?: string[];
  overlap?: string;
  origin: 'kept' | 'gone';
  /** The stop on the other side of the origin switch. */
  toggle: string;
  short: string;
  label: string;
  claims: string[];
  cites?: string[];
  says: string;
  limit: string;
  path?: Stop;
}

export interface InclusionSet {
  id: string;
  kind: 'inclusions';
  anchor: string;
  label: string;
  status: string;
  reviewer: { name: string; date?: string } | null;
  source: string;
  signature: string;
  text: string;
  universe: string;
  classes: Record<string, ClassTerm>;
  examples: Specimen[];
  links: InclusionLink[];
  overlaps: Overlap[];
  /** The functor and the name of its value at the anchor. */
  functor: { name: string; value: string; facts: Record<string, string>; lands: string; misses: string };
  worked: { example: string; a: number; pointsClaim: string; shift: string; shiftClaim: string; kept: string; free: string;
    /** Calculated by the build: the rational points, where the translation sends each, and the two counts. */
    points: string[]; moves: number[]; counts: { kept: number; free: number } };
  /** The drawn order, smaller class first. */
  order: [string, string][];
  /** Rectangles [left, bottom, right, top] and points, in thousandths. Position inside or outside says what the examples say; size and distance say nothing. */
  layout: { regions: Record<string, [number, number, number, number]>; examples: Record<string, [number, number]> };
  stops: InclusionStop[];
}

/* ---------------- orders ---------------- */

type Pairs = readonly (readonly [string, string])[];

/** Everything that contains a class, by the given inclusions. */
export function above(pairs: Pairs, start: string): Set<string> {
  const seen = new Set<string>();
  const queue = [start];
  while (queue.length) {
    const at = queue.pop()!;
    for (const [a, b] of pairs) if (a === at && !seen.has(b)) { seen.add(b); queue.push(b); }
  }
  return seen;
}

/** The inclusions that do not follow from others, or null when they run in a circle. */
export function hasse(pairs: Pairs): [string, string][] | null {
  const kept = [...new Map(pairs.map(([a, b]) => [a + '\n' + b, [a, b] as [string, string]])).values()];
  if (kept.some(([a]) => above(kept, a).has(a))) return null;
  return kept.filter(([a, b]) => !above(kept.filter((p) => p[0] !== a || p[1] !== b), a).has(b));
}

/* ---------------- the worked curve ---------------- */

const point = (x: number | null) => (x === null ? 'O' : `(${x}, 0)`.replace('-', '−'));

/** The points of order at most two on y² = x³ + ax for a = −n², the translations by them, and the automorphisms over ℚ.
    The line through (r, 0) and (s, 0) meets the curve again at x = −r − s, because the three roots add up to zero. */
export function workedCurve(a: number): { points: string[]; moves: Record<string, number[]>; kept: number; free: number } | null {
  const n = Math.round(Math.sqrt(-a));
  if (!(a < 0) || n * n !== -a) return null;
  const xs: (number | null)[] = [null, 0, n, -n];
  const add = (p: number | null, q: number | null) => (p === null ? q : q === null ? p : p === q ? null : 0 - p - q);
  /* x ↦ u²x, y ↦ u³y with u⁴ = 1 keep O. A rational u has p⁴ = q⁴, so u = ±1. */
  const kept = [1, -1].filter((u) => u ** 4 === 1).length;
  return {
    points: xs.map(point),
    moves: Object.fromEntries(xs.map((t) => [point(t), xs.map((x) => xs.indexOf(add(x, t)))])),
    kept,
    free: kept * xs.length,
  };
}

/** A point of the worked curve in the plane, or O with both coordinates infinite. */
export type PlanePoint = [number, number];
export const planePoint = (text: string): PlanePoint => (text === 'O' ? [Infinity, Infinity] : (text.replace(/[()]/g, '').replace(/−/g, '-').split(', ').map(Number) as PlanePoint));

/** The real roots of x³ + ax + b in order, for a cubic without a double root. */
function realRoots(a: number, b: number): number[] {
  if (b === 0) return a < 0 ? [-Math.sqrt(-a), 0, Math.sqrt(-a)] : [0];
  if (4 * a ** 3 + 27 * b ** 2 < 0) {
    const m = 2 * Math.sqrt(-a / 3);
    const t = Math.acos((3 * b) / (a * m)) / 3;
    return [0, 1, 2].map((k) => m * Math.cos(t - (2 * Math.PI * k) / 3)).sort((x, y) => x - y);
  }
  const s = Math.sqrt(b ** 2 / 4 + a ** 3 / 27);
  return [Math.cbrt(-b / 2 + s) + Math.cbrt(-b / 2 - s)];
}

/** The real pieces of a smooth curve y² = x³ + ax + b, each as a closed run of points: the oval when there is one, then the branch through O. */
export function realPieces(a: number, b = 0, steps = 96): PlanePoint[][] {
  const roots = realRoots(a, b);
  const last = roots[roots.length - 1];
  const reach = Math.max(1, Math.abs(last));
  const height = (x: number) => Math.sqrt(Math.max(0, x ** 3 + a * x + b));
  const run = (x: (f: number) => number) => Array.from({ length: steps }, (_, i): PlanePoint => {
    const f = (i / steps) * 2 * Math.PI;
    const at = x(f);
    return at === Infinity ? [Infinity, Infinity] : [at, (i * 2 < steps ? 1 : -1) * height(at)];
  });
  const share = (f: number) => (1 - Math.cos(f)) / 2;
  return [
    ...(roots.length === 3 ? [run((f) => roots[0] + (roots[1] - roots[0]) * share(f))] : []),
    /* x runs from the last root to infinity and back; halfway stands O. */
    run((f) => { const u = share(f); return u > 1 - 1e-9 ? Infinity : last + (reach * u) / (1 - u); }),
  ];
}

/* ---------------- queries ---------------- */

/** Membership, the functor, its value at one object, and inclusion. */
export type ArrowKind = 'member' | 'forget' | 'value' | 'inside';
/** The three inclusions, each with what its claim has to state. */
const STATES: Record<string, string> = { 'ET01.subclass-of': 'class-inclusion', 'ET01.subcategory-of': 'subcategory', 'ET01.full-subcategory-of': 'full-subcategory' };
const ARROW: Record<string, ArrowKind> = { 'ET01.instance-of': 'member', 'ET03.forget-structure': 'forget', 'ET03.apply-functor': 'value', ...Object.fromEntries(Object.keys(STATES).map((t) => [t, 'inside'])) };
export const arrowKind = (l: InclusionLink): ArrowKind | undefined => ARROW[l.steps[0]];

export const inclusionSet = (data: AtlasData, id: string): InclusionSet | null => {
  const c = data.evidence?.comparisons?.[id];
  return c?.kind === 'inclusions' ? c : null;
};

export function inclusionsAt(data: AtlasData, recordId: string): InclusionSet[] {
  return Object.values(data.evidence?.comparisons ?? {}).filter((c): c is InclusionSet => c.kind === 'inclusions' && c.anchor === recordId);
}

export interface InclusionView {
  set: InclusionSet;
  stop: InclusionStop;
  links: (InclusionLink & { arrow: ArrowKind; verdict: Verdict })[];
  /** The leading link of this stop. */
  link: (InclusionLink & { arrow: ArrowKind; verdict: Verdict }) | null;
  /** The classes the curve lies in, largest first. A boundary whose claim does not count is not verified. */
  regions: { id: string; label: string; verdict: Verdict }[];
  /** An open overlap counts when its claim counts, and the claim then says that nobody knows. */
  overlap: (Overlap & { open: boolean; verdict: Verdict }) | null;
  /** The examples this stop needs: the curve itself, one outside each class, and the corners of an overlap. */
  shown: string[];
  /** The translation, as its claim states it. */
  map: string;
  /** The two numbers of automorphisms, each under the claim that states it. */
  counts: { kept: Verdict; free: Verdict };
  /** What the functor keeps and loses, each with its claim. */
  facts: { predicate: string; yes: boolean; claim: string; verdict: Verdict }[];
  order: { nodes: { id: string; label: string; level: number }[]; lines: { from: string; to: string; outside: string | null; verdict: Verdict }[] };
  /** Whether every claim behind the table of examples counts: the inclusions and both kinds of overlap. */
  table: Verdict;
  verdict: Verdict;
  preview: boolean;
  claims: string[];
  accepted: number;
}

const FINE: Verdict = { ok: true, reason: '' };

/** The class or overlap a name stands for, in words. */
export const className = (set: InclusionSet, id: string): string => set.classes[id]?.label ?? set.overlaps.find((o) => o.id === id)?.label ?? id;

/** Every inclusion that something verifies: the links, the class each property speaks about, and the overlaps that are decided. */
const verifiedPairs = (set: InclusionSet): [string, string][] => [
  ...set.links.filter((l) => arrowKind(l) === 'inside').map((l): [string, string] => [l.from, l.to]),
  ...Object.entries(set.classes).flatMap(([k, c]): [string, string][] => (c.on ? [[k, c.on]] : [])),
  ...set.overlaps.filter((o) => o.both !== null).flatMap((o): [string, string][] => [[o.id, o.first], [o.id, o.second]]),
];

/** Whether an example lies in a class: what the packet states, or no when it lies outside of a larger class. Null means that nothing is claimed. */
export function liesIn(set: InclusionSet, example: string, id: string): boolean | null {
  const stated = set.examples.find((e) => e.id === example)?.in ?? {};
  return stated[id] ?? ([...above(verifiedPairs(set), id)].some((k) => stated[k] === false) ? false : null);
}

export function inclusions(data: AtlasData, id: string, stopId: string, filter: EvidenceFilter = 'reviewed'): InclusionView | null {
  const view = data.evidence;
  const set = inclusionSet(data, id);
  const stop = set?.stops.find((s) => s.id === stopId);
  if (!view || !set || !stop) return null;
  const check = (ids: readonly string[]) => ids.map((c) => claimVerdict(view, c, filter)).find((v) => !v.ok) ?? FINE;
  const links = set.links.map((l) => ({ ...l, arrow: arrowKind(l)!, verdict: check(l.witness) }));
  const inside = links.filter((l) => l.arrow === 'inside');
  const judge = (o: Overlap) => (o.both === null ? claimVerdict(view, o.claim, filter, 'unknown') : check([o.claim]));
  const asked = set.overlaps.find((o) => o.id === stop.overlap);
  const overlap = asked ? { ...asked, open: asked.both === null, verdict: judge(asked) } : null;
  const depth = (n: string): number => Math.max(0, ...set.order.filter((p) => p[0] === n).map((p) => depth(p[1]) + 1));
  const nodes = [...new Set(set.order.flat())].map((n) => ({ id: n, label: className(set, n), level: depth(n) })).sort((a, b) => a.level - b.level);
  const lines = set.order.map(([from, to]) => {
    const l = inside.find((k) => k.from === from && k.to === to);
    const o = set.overlaps.find((k) => k.id === from || (k.second === from && k.both !== null));
    return { from, to, outside: l?.outside ?? (o && (o.id !== from ? o.neither : to === o.first ? o.firstOnly : o.secondOnly)) ?? null, verdict: l?.verdict ?? (o ? check([o.claim]) : FINE) };
  });
  /* The card shows both numbers of automorphisms at either step about maps. */
  const claims = claimClosure(view, [...stop.claims, ...(stop.cites ?? []), ...(stop.picture === 'curve' ? [set.worked.kept, set.worked.free] : []), ...set.links.flatMap((l) => l.witness), ...set.overlaps.map((o) => o.claim), set.worked.pointsClaim]);
  return {
    set,
    stop,
    links,
    link: links.find((l) => l.over === stop.links?.[0]) ?? null,
    regions: [...inside].reverse().map((l) => ({ id: l.to, label: className(set, l.to), verdict: l.verdict }))
      .concat(inside.slice(0, 1).map((l) => ({ id: l.from, label: className(set, l.from), verdict: l.verdict }))),
    overlap,
    shown: [...new Set([set.worked.example, ...inside.map((l) => l.outside!), ...(stop.origin === 'gone' ? [set.functor.misses] : []),
      ...(overlap ? [overlap.both, overlap.firstOnly, overlap.secondOnly, overlap.neither].flatMap((e) => e ?? []) : [])])],
    map: view.claims[set.worked.shiftClaim]?.value ?? '',
    counts: { kept: check([set.worked.kept]), free: check([set.worked.free]) },
    facts: Object.entries(set.functor.facts).map(([predicate, claim]) => ({ predicate, claim, yes: view.claims[claim]?.value === 'true', verdict: check([claim]) })),
    order: { nodes, lines },
    table: [...inside.map((l) => l.verdict), ...set.overlaps.map(judge)].find((v) => !v.ok) ?? FINE,
    verdict: overlap?.verdict ?? check(stop.claims),
    preview: !set.reviewer?.name,
    claims,
    accepted: claims.filter((c) => view.claims[c]?.editStatus === 'accepted').length,
  };
}

/** What the build must get right about the inclusions, checked again in the viewer. */
export function inclusionProblems(data: AtlasData, set: InclusionSet): string[] {
  const out: string[] = [];
  const claims = data.evidence!.claims;
  const fail = (m: string) => out.push(`${set.id}: ${m}`);
  const inUniverse = (k: string) => ['universe', 'predicate'].includes(set.classes[k]?.kind);
  const functor = set.links.find((l) => arrowKind(l) === 'forget');
  const about = (i: string, predicate: string, domain: Record<string, string>) =>
    claims[i]?.predicate === predicate && Object.keys({ ...claims[i].domain, ...domain }).every((k) => claims[i].domain?.[k] === domain[k]);

  const pairs: [string, string][] = [];
  for (const l of set.links) {
    const arrow = arrowKind(l);
    if (!arrow || l.steps.length !== 1) fail(`${l.over}: ${l.steps.join(' ')} draws no link here`);
    else if (!l.witness.length) fail(`${l.over}: needs a witness`);
    else if (arrow === 'inside') {
      pairs.push([l.from, l.to]);
      if (!inUniverse(l.from) || !inUniverse(l.to)) fail(`${l.over}: only a property of the common universe has a boundary`);
      if (l.witness.length !== 1 || !about(l.witness[0], STATES[l.steps[0]], { smaller: l.from, larger: l.to })) fail(`${l.over}: no claim puts ${l.from} inside ${l.to}`);
      const e = set.examples.find((s) => s.id === l.outside);
      if (!e || e.in[l.to] !== true || e.in[l.from] !== false) fail(`${l.over}: needs an example that lies only in ${l.to}`);
    } else if (arrow === 'member') {
      /* The pair lies among the pairs and its curve among the curves. */
      if (l.to !== (l.from === set.anchor ? functor?.from : l.from === set.functor.value ? functor?.to : undefined)) fail(`${l.over}: ${l.from} is no member of ${l.to}`);
    } else if (arrow === 'value') {
      if (l.from !== set.anchor || l.to !== set.functor.value || set.classes[l.to]) fail(`${l.over}: must be the value of ${set.functor.name} at ${set.anchor}`);
    } else if (inUniverse(l.from) || !inUniverse(l.to)) fail(`${l.over}: leads to the wrong side`);
    else if (claims[set.functor.facts['faithful-on']]?.value !== 'true' || claims[set.functor.facts['full-on']]?.value !== 'false') fail(`${l.over}: a functor forgets structure when it is faithful and not full`);
  }
  const facts = Object.entries(set.functor.facts);
  for (const [p, i] of facts) if (!about(i, p, { functor: set.functor.name }) || !['true', 'false'].includes(claims[i].value)) fail(`${i} does not say whether ${set.functor.name} is ${p.replace(/-on$/, '')}`);
  if (claims[set.functor.facts['essentially-surjective-on']]?.value !== 'false') fail(`${set.functor.name} misses ${set.functor.misses}, so it is not essentially surjective`);
  const kinds = set.links.map(arrowKind);
  if (['forget', 'value'].some((k) => kinds.filter((x) => x === k).length !== 1) || kinds.filter((k) => k === 'member').length !== 2) fail('needs one functor, its value at the anchor, and one class for each of the two');
  if (hasse(pairs) === null) return [...out, `${set.id}: the inclusions run in a circle`];

  const decided = set.overlaps.filter((o) => o.both !== null);
  for (const o of set.overlaps) {
    if (!about(o.claim, 'class-overlap', { first: o.first, second: o.second })) fail(`${o.id}: ${o.claim} is about other classes`);
    if ((claims[o.claim]?.mathStatus === 'unknown') !== (o.both === null)) fail(`${o.id}: a decided overlap has a joint witness, and an open one has none`);
    const has = (id: string | null, a: boolean, b: boolean) => { const e = set.examples.find((s) => s.id === id); return e?.in[o.first] === a && e?.in[o.second] === b; };
    if (o.both === null ? set.examples.some((e) => has(e.id, true, true)) : !has(o.both, true, true)) fail(`${o.id}: the joint witness is wrong`);
    if (!has(o.firstOnly, true, false) || !has(o.secondOnly, false, true) || !has(o.neither, false, false)) fail(`${o.id}: an example stands in the wrong corner`);
  }
  const verified = verifiedPairs(set);
  for (const e of set.examples)
    for (const [k, yes] of Object.entries(e.in)) if (yes && [...above(verified, k)].some((b) => e.in[b] !== true)) fail(`${e.id} lies in ${k} but not in a larger class`);
  const nodes = new Set(set.order.flat());
  if ([...pairs.flat(), ...decided.map((o) => o.id)].some((n) => !nodes.has(n))) fail('the order leaves out a class');
  const want = (hasse(verified) ?? []).filter((p) => p.every((n) => nodes.has(n)));
  const text = (ps: Pairs) => ps.map((p) => p.join('<')).sort().join(' ');
  if (text(want) !== text(set.order)) fail('the drawn order is not the verified one without its duplicates');
  if (set.overlaps.some((o) => o.both === null && nodes.has(o.first) && nodes.has(o.second))) fail('the order holds two classes whose overlap is open');

  const { regions, examples: dots } = set.layout;
  const holds = (k: string, x: number, y: number) => { const b = regions[k]; return !!b && b[0] < x && x < b[2] && b[1] < y && y < b[3]; };
  const missing = Object.keys(set.classes).filter((k) => !regions[k]);
  if (missing.length) return [...out, `${set.id}: the drawing leaves out ${missing.join(', ')}`];
  for (const [a, b] of verified) if (regions[a] && !(holds(b, regions[a][0], regions[a][1]) && holds(b, regions[a][2], regions[a][3]))) fail(`the drawing puts ${a} outside of ${b}`);
  if (functor) {
    const [a, b] = [regions[functor.from], regions[set.universe]];
    if (!(a[2] < b[0] || b[2] < a[0] || a[3] < b[1] || b[3] < a[1])) fail(`the drawing puts ${functor.from} into the universe`);
  }
  for (const e of set.examples) for (const [k, yes] of Object.entries(e.in)) if (!dots[e.id] || holds(k, ...dots[e.id]) !== yes) fail(`the drawing puts ${e.id} on the wrong side of ${k}`);

  const w = set.worked;
  const curve = workedCurve(w.a);
  if (!curve || curve.points.join() !== w.points.join() || curve.moves[w.shift]?.join() !== w.moves.join() || curve.kept !== w.counts.kept || curve.free !== w.counts.free) fail('the two calculations of the worked curve disagree');
  for (const s of set.stops) {
    if (!set.stops.some((t) => t.id === s.toggle && t.origin !== s.origin)) fail(`${s.id}: the switch does not change the origin`);
    if (s.path && s.path.chips.map((c) => c[0]).join() !== data.principles.map((p) => p.id).join()) fail(`${s.id}: a stop has one chip per principle, in order`);
  }
  return out;
}
