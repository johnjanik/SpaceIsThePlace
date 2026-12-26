/* One identity followed through one chart (VI06): two routes with the same
   ends and one position that stays empty. A link counts only claims scoped to
   that identity, whatever else supports the same arrow. Walking back is
   navigation: a link has conditions for a return, never an inverse. */
import type { AtlasData, RecordEntry } from './types.js';
import { claimClosure, claimVerdict, type EvidenceFilter, type EvidenceView, type Verdict } from './evidence.js';
import { gaussianCoefficient, type Newform } from './newform.js';
import { pointCount, type Example, type ObservationSet, type Stop } from './observation.js';

export interface CircuitLink {
  /** The chart arrow this link rides on. */
  over: string;
  /** Chart positions, in the direction of the arrow. */
  from: string;
  to: string;
  label: string;
  steps: string[];
  slots: Record<string, string>;
  result: string;
  scope: { key: string; text: string };
  witness: string[];
  /** Claims on the same arrow about something else. They never support this link. */
  elsewhere: { claim: string; identity: string | null }[];
}

export interface Factor {
  example: string;
  points: number;
  trace: number;
  /** det(1 − T·Frobenius) on E06, for geometric Frobenius. */
  text: string;
  /** The same with arithmetic Frobenius on E06, to show that the convention matters. */
  arithmetic: string;
  /** The coefficient of the curve's newform at the same prime, found without counting. */
  coefficient: number;
  /** The claim that states the count, and the one that states the newform. */
  claim: string;
  form: string;
}

export interface CircuitStop {
  id: string;
  kind: 'binding' | 'link' | 'factor' | 'theorem' | 'empty';
  short: string;
  label: string;
  link?: string;
  prime?: number;
  /** The auxiliary prime of E06, always different from the prime of the factor. */
  ell?: number;
  claims: string[];
  /** Claims the text mentions without resting on them. */
  cites?: string[];
  source?: string;
  says: string;
  limit: string;
  path: Stop;
  factors?: Factor[];
}

export interface CircuitSet {
  id: string;
  kind: 'circuit';
  anchor: string;
  label: string;
  status: string;
  reviewer: { name: string; date?: string } | null;
  source: string;
  signature: string;
  text: string;
  binding: { record: string; chart: string; identity: string; enters: string; claims: string[]; source: string };
  links: CircuitLink[];
  paths: { id: string; label: string; links: string[] }[];
  /** The observation set whose two curves are worked out. */
  examples: string;
  /** The record at the modular position, and what it is for each worked curve. */
  form: string;
  newforms: Newform[];
  empty: { world: string; label: string; elsewhere: { over: string; claims: number; identities: string[]; blocked: boolean; reason: string }[] };
  layout: Record<string, [number, number]>;
  stops: CircuitStop[];
}

/* ---------------- one Euler factor ---------------- */

const isPrime = (n: number) => n > 1 && Array.from({ length: n - 2 }, (_, i) => i + 2).every((d) => n % d !== 0);

/** 1 + bT + cT², where b and c share the denominator den. */
function polynomial(b: number, c: number, den = 1): string {
  const gcd = (x: number, y: number): number => (y ? gcd(y, x % y) : Math.abs(x));
  return [[b, 'T'] as const, [c, 'T²'] as const].reduce((out, [q, t]) => {
    if (q === 0) return out;
    const g = gcd(q, den);
    const n = Math.abs(q) / g;
    return `${out} ${q < 0 ? '−' : '+'} ${n === 1 ? '' : n}${t}${den / g === 1 ? '' : '/' + den / g}`;
  }, '1');
}

/** The good Euler polynomial at p, or the reason there is none to show. */
export function eulerFactor(e: { a: number; b: number }, p: number, ell: number): Omit<Factor, 'example' | 'coefficient' | 'claim' | 'form'> | { declined: string } {
  if (!isPrime(p) || !isPrime(ell)) return { declined: 'p and ℓ must be primes.' };
  if (p === ell) return { declined: `With ℓ = ${p} the representation E06 is ramified at ${p}, so Frobenius has no trace there. Choose another ℓ.` };
  const c = pointCount(e, p);
  if (!c) return { declined: `The equation is singular modulo ${p}. That alone does not decide the factor there.` };
  return { points: c.total, trace: c.trace, text: polynomial(-c.trace, p), arithmetic: polynomial(-c.trace, 1, p) };
}

/* ---------------- queries ---------------- */

export const circuitSet = (data: AtlasData, id: string): CircuitSet | null => {
  const c = data.evidence?.comparisons?.[id];
  return c?.kind === 'circuit' ? c : null;
};

const identityOf = (data: AtlasData, set: CircuitSet) => data.charts.get(set.binding.chart)?.identities[set.binding.identity];

/** The records a reader can enter the circuit from: its anchor and the occupied positions of its identity. */
export function circuitEntries(data: AtlasData, set: CircuitSet): string[] {
  return [set.anchor, ...Object.values(identityOf(data, set)?.dots ?? {}).flatMap((d) => (d ? [d.ref] : []))];
}

export function circuitsAt(data: AtlasData, recordId: string): CircuitSet[] {
  return Object.values(data.evidence?.comparisons ?? {}).filter((c): c is CircuitSet => c.kind === 'circuit' && circuitEntries(data, c).includes(recordId));
}

/** The stop that shows a position being reached: the first link into it, or where the anchor enters. */
export function stopAt(set: CircuitSet, world: string): string {
  if (world === set.empty.world) return set.stops.find((s) => s.kind === 'empty')!.id;
  if (world === set.binding.enters) return set.stops.find((s) => s.kind === 'binding')!.id;
  const into = set.links.filter((l) => l.to === world);
  return set.stops.find((s) => (into.length > 1 ? s.kind === 'theorem' : s.link === into[0]?.over))!.id;
}

/** Claims about one identity on one chart arrow. The arrow's other claims are left out on purpose. */
export function identityWitnesses(view: EvidenceView, chart: string, over: string, identity: string): string[] {
  return Object.keys(view.claims).filter((i) => {
    const { subject, domain } = view.claims[i];
    return subject.type === 'chart-edge' && subject.chart === chart && subject.ref === over && domain?.identity === identity;
  });
}

export interface LinkView extends CircuitLink {
  source: string;
  target: string;
  verdict: Verdict;
}

export interface CircuitView {
  set: CircuitSet;
  stop: CircuitStop;
  links: LinkView[];
  paths: { id: string; label: string; links: string[]; verdict: Verdict }[];
  dots: { world: string; name: string; record: RecordEntry | null }[];
  /** Links drawn at full strength at this stop. */
  lit: string[];
  /** The count and the newform stand on different claims, so each has its own verdict. */
  factors: { example: Example; factor: Factor; verdict: Verdict; form: Verdict }[];
  /** The newforms of the worked curves, at the step that reaches them and beside each factor. */
  newforms: { example: Example; newform: Newform; verdict: Verdict }[];
  /** Whether the stop may be read as a result. An empty position never is one. */
  verdict: Verdict;
  preview: boolean;
  claims: string[];
  accepted: number;
}

const FINE: Verdict = { ok: true, reason: '' };

export function circuit(data: AtlasData, id: string, stopId: string, filter: EvidenceFilter = 'reviewed'): CircuitView | null {
  const view = data.evidence;
  const set = circuitSet(data, id);
  const stop = set?.stops.find((s) => s.id === stopId);
  const ident = set && identityOf(data, set);
  if (!view || !set || !stop || !ident) return null;
  const check = (ids: readonly string[]) => ids.map((c) => claimVerdict(view, c, filter)).find((v) => !v.ok);
  const { chart, identity } = set.binding;
  const refOf = (w: string) => ident.dots[w]?.ref ?? '';

  const links: LinkView[] = set.links.map((l) => {
    const own = identityWitnesses(view, chart, l.over, identity);
    const lost = l.witness.find((w) => !own.includes(w));
    const reason = lost && !view.claims[lost] ? `${lost} is missing` : lost ? `${lost} is not about ${identity}` : own.length ? '' : `no claim about ${identity} supports it`;
    return { ...l, source: refOf(l.from), target: refOf(l.to), verdict: reason ? { ok: false, reason } : check(l.witness) ?? FINE };
  });
  const by = new Map(links.map((l) => [l.over, l]));
  const paths = set.paths.map((p) => {
    const broken = p.links.map((o) => by.get(o)!).find((l) => !l.verdict.ok);
    return { ...p, verdict: broken ? { ok: false, reason: `${broken.label} is unavailable: ${broken.verdict.reason}` } : FINE };
  });
  const twist = view.comparisons[set.examples] as ObservationSet;
  const curve = (example: string) => twist.examples.find((e) => e.id === example)!;
  const factors = (stop.factors ?? []).map((factor) => ({ factor, example: curve(factor.example), verdict: check([factor.claim]) ?? FINE, form: check([factor.form]) ?? FINE }));
  const newforms = stop.kind === 'factor' || (stop.link && by.get(stop.link)!.target === set.form)
    ? set.newforms.map((newform) => ({ newform, example: curve(newform.example), verdict: check([newform.claim]) ?? FINE })) : [];

  /* The theorem compares both routes, so it needs both. */
  const verdict: Verdict =
    stop.kind === 'empty' ? { ok: false, reason: 'nothing is compared' }
    : stop.kind === 'link' ? by.get(stop.link!)!.verdict
    : (stop.kind === 'theorem' ? paths.find((p) => !p.verdict.ok)?.verdict : undefined) ?? check(stop.claims) ?? factors.find((f) => !f.verdict.ok)?.verdict ?? FINE;

  const claims = claimClosure(view, [...stop.claims, ...factors.map((f) => f.factor.claim), ...newforms.map((f) => f.newform.claim), ...(stop.cites ?? []), ...set.binding.claims, ...set.links.flatMap((l) => l.witness)]);
  const worlds = data.charts.get(chart)!.worlds;
  return {
    set,
    stop,
    links,
    paths,
    dots: Object.keys(ident.dots).map((world) => ({ world, name: worlds[world].name, record: data.records.get(refOf(world)) ?? null })),
    lit: stop.kind === 'link' ? [stop.link!] : stop.kind === 'factor' || stop.kind === 'theorem' ? links.map((l) => l.over) : [],
    factors,
    newforms,
    verdict,
    preview: !set.reviewer?.name,
    claims,
    accepted: claims.filter((c) => view.claims[c]?.editStatus === 'accepted').length,
  };
}

/** What the build must get right about a circuit, checked again in the viewer. */
export function circuitProblems(data: AtlasData, set: CircuitSet): string[] {
  const out: string[] = [];
  const view = data.evidence!;
  const ident = identityOf(data, set);
  if (!ident) return [`${set.id}: ${set.binding.chart} has no identity ${set.binding.identity}`];
  if (set.binding.record !== set.anchor || !data.records.has(set.anchor)) out.push(`${set.id}: the binding must start at the anchor`);
  const given = new Map(ident.edges.map((e) => [e.over, e]));
  if (set.links.map((l) => l.over).sort().join() !== [...given.keys()].sort().join()) out.push(`${set.id}: links differ from those of ${set.binding.identity}`);
  for (const l of set.links) {
    const g = given.get(l.over);
    if (g && (g.a !== l.from || g.b !== l.to)) out.push(`${set.id}/${l.over}: runs against its arrow`);
    for (const w of l.witness) {
      const whose = view.claims[w]?.domain?.identity;
      if (view.claims[w] && whose !== set.binding.identity) out.push(`${set.id}/${l.over}: ${w} is about ${whose ?? 'no identity'}`);
    }
  }
  if (ident.dots[set.empty.world] !== null) out.push(`${set.id}: ${set.empty.world} is not empty`);
  if (set.paths.flatMap((p) => p.links).sort().join() !== set.links.map((l) => l.over).sort().join()) out.push(`${set.id}: the paths must use every link once`);
  const twist = view.comparisons[set.examples];
  if (twist?.kind !== 'observation') return [...out, `${set.id}: examples ${set.examples} unresolved`];
  if (set.newforms.map((f) => f.example).join() !== twist.examples.map((e) => e.id).join()) return [...out, `${set.id}: needs one newform for each worked curve, in order`];
  for (const f of set.newforms)
    if (f.coefficients.some((a, i) => a !== gaussianCoefficient(i + 1, f.symbol))) out.push(`${set.id}/${f.example}: the two calculations of the newform disagree`);
  for (const s of set.stops) {
    if (s.path?.chips?.map((c) => c[0]).join() !== data.principles.map((p) => p.id).join()) out.push(`${set.id}/${s.id}: a stop has one chip per principle, in order`);
    if (s.kind !== 'factor') continue;
    const again = twist.examples.map((e, i) => ({ example: e.id, ...eulerFactor(e, s.prime!, s.ell!), coefficient: gaussianCoefficient(s.prime!, set.newforms[i].symbol) }));
    for (const f of again) if ('trace' in f && f.trace !== f.coefficient) out.push(`${set.id}/${s.id}: the count and the newform differ for ${f.example}`);
    if (JSON.stringify(again) !== JSON.stringify((s.factors ?? []).map(({ claim: _c, form: _f, ...f }) => f))) out.push(`${set.id}/${s.id}: the two calculations disagree`);
  }
  return out;
}
