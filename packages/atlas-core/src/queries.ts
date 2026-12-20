/* Deterministic queries over AtlasData: plain render data out, stable IDs,
   parking with reasons, never a silent zero. Mirrors the accepted prototypes. */
import type { AtlasData, Chart, Panel, RecordEntry } from './types.js';
import { visibility, type Mat } from './frame.js';

/** Resolve a lane id, honoring the 'defaultDimLane' sentinel per record. */
export function resolveLane(rec: RecordEntry, lane: string): string | undefined {
  return lane === 'defaultDimLane' ? rec.defaultDimLane : lane;
}

export function measurement(rec: RecordEntry, lane: string): number | undefined {
  const ln = resolveLane(rec, lane);
  if (!ln) return undefined;
  return rec.measurements?.[ln];
}

/* ---------------- wheel ---------------- */

export interface WheelEntry {
  id: string;
  label: string;
  name: string;
  /** Display-normalized coordinates per principle (cycle order); 0 where parked. */
  vector: number[];
  /** Park reason per principle, or null. */
  parks: (string | null)[];
  /** Five-row card: [principleId, text, rank] per principle. */
  info: [string, string, string][];
  /** Normalized conjectural alternative for a principle index, if any. */
  alt?: { index: number; value: number };
}

export function wheelEntries(data: AtlasData): WheelEntry[] {
  const { principles, wheelView } = data;
  return wheelView.records.map((id) => {
    const r = data.records.get(id);
    if (!r) throw new Error(`wheel view references missing record ${id}`);
    const vector: number[] = [];
    const parks: (string | null)[] = [];
    const info: [string, string, string][] = [];
    let alt: WheelEntry['alt'];
    principles.forEach((p, idx) => {
      const laneSel = wheelView.principleLanes[p.id];
      const ln = laneSel ? resolveLane(r, laneSel) : undefined;
      const m = ln ? r.measurements?.[ln] : undefined;
      const park = r.principleParks?.[p.id] ?? null;
      parks.push(park);
      vector.push(park !== null || m === undefined ? 0 : m / p.displayDivisor);
      const row = r.principles?.[p.id];
      info.push([p.id, row?.text ?? '', row?.rank ?? '']);
      if (ln && r.conjectural && r.conjectural[ln] !== undefined)
        alt = { index: idx, value: r.conjectural[ln] / p.displayDivisor };
    });
    const entry: WheelEntry = { id, label: r.label ?? r.id, name: r.name, vector, parks, info };
    if (alt) entry.alt = alt;
    return entry;
  });
}

/** A record parks under a frame when it lacks a value on an axis whose window
    visibility exceeds the threshold. Returns the first such axis index, or -1. */
export function parkedAxis(entry: WheelEntry, F: Mat, threshold = 0.3, visible = 3): number {
  for (let a = 0; a < entry.parks.length; a++)
    if (entry.parks[a] !== null && visibility(F, a, visible) > threshold) return a;
  return -1;
}

export function parkedCount(entries: WheelEntry[], F: Mat, threshold = 0.3): number {
  let c = 0;
  for (const e of entries) if (parkedAxis(e, F, threshold) >= 0) c++;
  return c;
}

/* ---------------- scaffold ---------------- */

export interface ScaffoldPlacement {
  id: string;
  value: number;
  panel: Panel;
}

export interface ScaffoldResult {
  floors: number[];
  placed: ScaffoldPlacement[];
  parked: { id: string; reason: string; ghost: boolean }[];
}

export function scaffold(data: AtlasData, uiLaneId: string): ScaffoldResult {
  const lane = data.lanes.find((l) => l.id === uiLaneId);
  if (!lane) throw new Error(`unknown ui lane ${uiLaneId}`);
  const laneSel = lane.ln ?? 'defaultDimLane';
  const placed: ScaffoldPlacement[] = [];
  const parked: ScaffoldResult['parked'] = [];
  for (const id of data.scaffoldView.placed) {
    const r = data.records.get(id);
    if (!r) throw new Error(`scaffold view references missing record ${id}`);
    const v = measurement(r, laneSel);
    if (v === undefined) parked.push({ id, reason: 'no value recorded in this lane', ghost: false });
    else placed.push({ id, value: v, panel: r.panel ?? 'base' });
  }
  for (const id of data.scaffoldView.gutter) {
    const r = data.records.get(id);
    if (!r) throw new Error(`scaffold gutter references missing record ${id}`);
    parked.push({ id, reason: r.dimPark ?? 'parked', ghost: r.status === 'ghost' });
  }
  const floors = [...new Set(placed.map((p) => p.value))].sort((a, b) => a - b);
  return { floors, placed, parked };
}

/* ---------------- charts ---------------- */

export interface ChartProfile {
  worlds: number;
  edges: number;
  dashed: number;
  scoped: number;
  ghosts: number;
  identities: number;
}

export function chartProfile(chart: Chart): ChartProfile {
  return {
    worlds: Object.keys(chart.worlds).length,
    edges: chart.edges.length,
    dashed: chart.edges.filter((e) => e.dashed).length,
    scoped: chart.edges.filter((e) => e.scope).length,
    ghosts: Object.values(chart.worlds).filter((w) => w.ghost).length,
    identities: Object.keys(chart.identities).length,
  };
}

export interface ConstellationDot {
  world: string;
  ref: string | null; // null: explicit empty socket
  record?: RecordEntry;
  col?: string;
}

export function constellation(data: AtlasData, chartId: string, identKey: string): ConstellationDot[] {
  const chart = data.charts.get(chartId);
  if (!chart) throw new Error(`unknown chart ${chartId}`);
  const ident = chart.identities[identKey];
  if (!ident) throw new Error(`chart ${chartId} has no identity ${identKey}`);
  const out: ConstellationDot[] = [];
  for (const [world, dot] of Object.entries(ident.dots)) {
    if (dot === null) {
      out.push({ world, ref: null });
      continue;
    }
    const record = data.records.get(dot.ref);
    if (!record) throw new Error(`constellation ref ${dot.ref} unresolved`);
    const entry: ConstellationDot = { world, ref: dot.ref, record };
    if (dot.col !== undefined) entry.col = dot.col;
    out.push(entry);
  }
  return out;
}

/* ---------------- route ---------------- */

export function traversedLinks(data: AtlasData, step: number): Set<number> {
  const out = new Set<number>();
  for (let i = 1; i <= step && i < data.route.steps.length; i++) {
    const l = data.route.steps[i].link;
    if (l !== undefined) out.add(l);
  }
  return out;
}

export function routeRecordForNode(data: AtlasData, nodeId: string): RecordEntry | undefined {
  const ref = data.route.nodes[nodeId]?.ref;
  return ref ? data.records.get(ref) : undefined;
}
