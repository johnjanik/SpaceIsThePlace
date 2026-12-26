/* Two curves under one observation (VI05). Exact arithmetic only: rationals as
   BigInt pairs, point counts by enumeration. scripts/build_evidence_view.py
   computes the same outputs independently and validateEvidence compares them. */
import type { AtlasData } from './types.js';
import { claimVerdict, type EvidenceFilter, type Verdict } from './evidence.js';

export interface Example {
  id: string;
  name: string;
  equation: string;
  a: number;
  b: number;
}

export interface Output {
  /** Equal keys are equal values. null is an absent value and equals nothing, itself included. */
  key: string | null;
  text: string;
  /** Affine points for x = 0 .. p-1. */
  counts?: number[];
  /** The claim that states this value. */
  claim?: string;
}

/** What the Route card says about one stop: the three traversal answers and one chip per principle. */
export interface Stop {
  same: string;
  forgot: string;
  back: string;
  chips: [string, 'kept' | 'changed' | 'lost' | 'gained', string][];
}

export interface Observation {
  id: string;
  recipe: 'isomorphism' | 'j' | 'trace';
  field?: 'Q' | 'Q(√2)';
  prime?: number;
  short: string;
  label: string;
  /** SN12 for equal values of one observation, SN02 for a scoped isomorphism. */
  notion: 'SN02' | 'SN12';
  /** General statements the reading relies on. */
  claims: string[];
  /** The claims that state the values, one per curve or one for the pair. */
  results: string[];
  source?: string;
  says: string;
  limit: string;
  path: Stop;
  outputs: Output[];
}

export interface ObservationSet {
  id: string;
  kind: 'observation';
  anchor: string;
  label: string;
  status: string;
  reviewer: { name: string; date?: string } | null;
  source: string;
  text: string;
  examples: [Example, Example];
  observations: Observation[];
  notes: { text: string; claims: string[]; source?: string }[];
}

/* ---------------- exact arithmetic ---------------- */

type Q = [bigint, bigint];
const gcd = (a: bigint, b: bigint): bigint => (b ? gcd(b, a % b) : a < 0n ? -a : a);
const frac = (n: bigint, d: bigint): Q => {
  const g = gcd(n, d) * (d < 0n ? -1n : 1n);
  return [n / g, d / g];
};
function sqrtExact(n: bigint): bigint | null {
  if (n < 0n) return null;
  let r = BigInt(Math.floor(Math.sqrt(Number(n))));
  while (r * r > n) r--;
  while ((r + 1n) * (r + 1n) <= n) r++;
  return r * r === n ? r : null;
}
function sqrtQ(q: Q | null): Q | null {
  const n = q && sqrtExact(q[0]);
  const d = q && sqrtExact(q[1]);
  return n !== null && d !== null ? [n, d] : null;
}

/** u with u⁴a₁ = a₂, over ℚ or ℚ(√d) with d > 0, for the curves y² = x³ + ax. */
export function scaling(a1: number, a2: number, d?: number): string | null {
  const q = frac(BigInt(a2), BigInt(a1));
  const x = sqrtQ(sqrtQ(q));
  if (x) return x[1] === 1n ? `${x[0]}` : `${x[0]}/${x[1]}`;
  if (d === undefined) return null;
  /* In a real quadratic field a fourth root of a rational is x or x√d. */
  const y = sqrtQ(sqrtQ(frac(q[0], q[1] * BigInt(d * d))));
  return y && `${y[0] === 1n ? '' : y[0]}√${d}${y[1] === 1n ? '' : '/' + y[1]}`;
}

/** Affine point counts by x and the trace, or null where the equation is singular modulo p. */
export function pointCount(e: { a: number; b: number }, p: number): { counts: number[]; total: number; trace: number } | null {
  const mod = (n: number) => ((n % p) + p) % p;
  if (mod(-16 * (4 * e.a ** 3 + 27 * e.b ** 2)) === 0) return null;
  const counts = Array.from({ length: p }, (_, x) => {
    const rhs = mod(x ** 3 + e.a * x + e.b);
    return Array.from({ length: p }, (_, y) => y).filter((y) => mod(y * y) === rhs).length;
  });
  const total = counts.reduce((s, n) => s + n, 1);
  return { counts, total, trace: p + 1 - total };
}

const signed = (n: number | string) => String(n).replace('-', '−');

export function computeOutputs(o: Observation, pair: readonly Example[]): Output[] {
  if (pair.some((e) => e.b !== 0 || e.a === 0)) throw new Error('the recipes cover y² = x³ + ax only');
  if (o.recipe === 'j')
    return pair.map((e) => {
      const cube = 4n * BigInt(e.a) ** 3n;
      const [n, d] = frac(1728n * cube, cube + 27n * BigInt(e.b) ** 2n);
      const j = d === 1n ? `${n}` : `${n}/${d}`;
      return { key: j, text: `j = ${signed(j)}` };
    });
  if (o.recipe === 'isomorphism') {
    const u = scaling(pair[0].a, pair[1].a, o.field === 'Q(√2)' ? 2 : undefined);
    return pair.map((e) => ({ key: u ? pair[0].id : e.id, text: u ? `≅ by u = ${u}` : `class of ${e.name}` }));
  }
  return pair.map((e) => {
    const c = pointCount(e, o.prime!);
    return c
      ? { key: String(c.trace), text: `${c.total} points, trace ${signed(c.trace)}`, counts: c.counts }
      : { key: null, text: `singular modulo ${o.prime}` };
  });
}

/* ---------------- the query ---------------- */

export interface Observed {
  set: ObservationSet;
  observation: Observation;
  rows: { example: Example; output: Output; formula?: string }[];
  /** Examples sharing a value. Absent values are in no group. */
  groups: { key: string; members: string[] }[];
  /** true, false, or null when there is nothing to compare. */
  same: boolean | null;
  verdict: Verdict;
  preview: boolean;
}

export const observationSet = (data: AtlasData, id: string): ObservationSet | null => {
  const c = data.evidence?.comparisons?.[id];
  return c?.kind === 'observation' ? c : null;
};

export function observationSetsAt(data: AtlasData, recordId: string): ObservationSet[] {
  return Object.values(data.evidence?.comparisons ?? {}).filter((c): c is ObservationSet => c.kind === 'observation' && c.anchor === recordId);
}

/** Every observation of a set in its order: the stops of its path. Each one starts from the curves, never from the stop before. */
export function observeAll(data: AtlasData, setId: string, filter: EvidenceFilter = 'reviewed'): Observed[] {
  return (observationSet(data, setId)?.observations ?? []).map((o) => observe(data, setId, o.id, filter)!);
}

const SUB = '₀₁₂₃₄₅₆₇₈₉';
const sub = (n: number) => [...String(n)].map((c) => SUB[Number(c)]).join('');

/** What both curves show under one observation. The curves themselves never merge. */
export function observe(data: AtlasData, setId: string, obsId: string, filter: EvidenceFilter = 'reviewed', swapped = false): Observed | null {
  const set = observationSet(data, setId);
  const observation = set?.observations.find((o) => o.id === obsId);
  if (!set || !observation) return null;
  const check = (ids: readonly string[]) => ids.map((c) => claimVerdict(data.evidence!, c, filter)).find((v) => !v.ok);
  const general = check(observation.claims);
  const pair = swapped ? [...set.examples].reverse() : set.examples;
  /* A value whose own claim is unusable is absent, while the other curve keeps its value. */
  const out: Output[] = computeOutputs(observation, pair).map((o, i) => {
    const { claim } = observation.outputs[set.examples.indexOf(pair[i])];
    return general || !claim || check([claim]) ? { key: null, text: 'unavailable', claim } : { ...o, claim };
  });
  const verdict: Verdict = general ?? check(observation.results) ?? { ok: true, reason: '' };
  const rows = pair.map((example, i) => {
    const row: Observed['rows'][number] = { example, output: out[i] };
    const p = observation.prime;
    if (p && out[i].counts) {
      const total = out[i].counts!.reduce((s, n) => s + n, 1);
      row.formula = `a${sub(p)} = ${p} + 1 − ${total} = ${signed(p + 1 - total)}`;
    }
    return row;
  });
  const groups: Observed['groups'] = [];
  for (const r of rows) {
    if (r.output.key === null) continue;
    const g = groups.find((x) => x.key === r.output.key);
    if (g) g.members.push(r.example.id);
    else groups.push({ key: r.output.key, members: [r.example.id] });
  }
  const same = rows.some((r) => r.output.key === null) ? null : groups.length === 1;
  return { set, observation, rows, groups, same, verdict, preview: !set.reviewer?.name };
}
